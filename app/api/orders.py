from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..models.user import User
from ..models.product import Product
from ..models.order import Order, OrderStatus, PaymentStatus
from ..models.order_item import OrderItem
from ..schemas.order import OrderCreate, OrderResponse, OrderUpdate, KHQRPaymentRequest, KHQRPaymentResponse
from ..auth.jwt import get_current_active_user, get_current_admin_user
from ..utils.order import generate_order_number
from ..utils.khqr import generate_khqr_qr_code, verify_khqr_payment

router = APIRouter(prefix="/api/orders", tags=["orders"])

@router.post("/", response_model=OrderResponse)
def create_order(
    order: OrderCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create a new order"""
    # Validate products and calculate total
    total_amount = 0.0
    order_items_data = []
    
    for item in order.order_items:
        product = db.query(Product).filter(Product.id == item.product_id).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {item.product_id} not found")
        
        if product.stock_quantity < item.quantity:
            raise HTTPException(
                status_code=400, 
                detail=f"Insufficient stock for product {product.name}"
            )
        
        # Calculate item total
        item_total = product.price * item.quantity
        total_amount += item_total
        
        order_items_data.append({
            "product_id": item.product_id,
            "quantity": item.quantity,
            "unit_price": product.price,
            "total_price": item_total
        })
        
        # Update product stock
        product.stock_quantity -= item.quantity
    
    # Create order
    db_order = Order(
        user_id=current_user.id,
        order_number=generate_order_number(),
        total_amount=total_amount,
        shipping_address=order.shipping_address,
        phone_number=order.phone_number,
        notes=order.notes
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    
    # Create order items
    for item_data in order_items_data:
        order_item = OrderItem(
            order_id=db_order.id,
            **item_data
        )
        db.add(order_item)
    
    db.commit()
    db.refresh(db_order)
    
    return db_order

@router.get("/")
def read_orders(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get user's orders"""
    try:
        print(f"Current user: {current_user.username}, is_admin: {current_user.is_admin}, user_id: {current_user.id}")
        
        # Use different approaches for admin vs users to avoid enum issues
        if current_user.is_admin:
            # Admin can see all orders - use raw SQL to bypass enum issues
            print("Executing admin query using raw SQL...")
            result = db.execute(
                "SELECT id, user_id, order_number, total_amount, status, payment_status, payment_method, shipping_address, phone_number, notes, created_at, updated_at FROM orders ORDER BY created_at DESC"
            )
            orders_data = result.fetchall()
            print(f"Admin raw SQL returned {len(orders_data)} orders")
            
            # Convert raw SQL data to dict format
            order_responses = []
            for order_row in orders_data:
                try:
                    order_dict = {
                        "id": order_row[0],
                        "user_id": order_row[1],
                        "order_number": order_row[2],
                        "total_amount": float(order_row[3]),
                        "status": order_row[4],
                        "payment_status": order_row[5],
                        "payment_method": order_row[6],
                        "shipping_address": order_row[7],
                        "phone_number": order_row[8],
                        "notes": order_row[9],
                        "created_at": order_row[10].isoformat() if order_row[10] else None,
                        "updated_at": order_row[11].isoformat() if order_row[11] else None,
                        "order_items": []
                    }
                    order_responses.append(order_dict)
                    print(f"Processed admin order: {order_dict['order_number']} (User ID: {order_dict['user_id']})")
                except Exception as e:
                    print(f"Error processing admin order row {order_row}: {e}")
                    continue
        else:
            # Regular users can only see their own orders - use raw SQL to avoid enum issues
            print(f"Executing user query for user_id: {current_user.id} using raw SQL...")
            result = db.execute(
                "SELECT id, user_id, order_number, total_amount, status, payment_status, payment_method, shipping_address, phone_number, notes, created_at, updated_at FROM orders WHERE user_id = ? ORDER BY created_at DESC",
                (current_user.id,)
            )
            orders_data = result.fetchall()
            print(f"User raw SQL returned {len(orders_data)} orders for user {current_user.id}")
            
            # Convert raw SQL data to dict format
            order_responses = []
            for order_row in orders_data:
                try:
                    order_dict = {
                        "id": order_row[0],
                        "user_id": order_row[1],
                        "order_number": order_row[2],
                        "total_amount": float(order_row[3]),
                        "status": order_row[4],
                        "payment_status": order_row[5],
                        "payment_method": order_row[6],
                        "shipping_address": order_row[7],
                        "phone_number": order_row[8],
                        "notes": order_row[9],
                        "created_at": order_row[10].isoformat() if order_row[10] else None,
                        "updated_at": order_row[11].isoformat() if order_row[11] else None,
                        "order_items": []
                    }
                    order_responses.append(order_dict)
                    print(f"Processed user order: {order_dict['order_number']}")
                except Exception as e:
                    print(f"Error processing user order row {order_row}: {e}")
                    continue
        
        print(f"Final order_responses count: {len(order_responses)}")
        return order_responses
        
    except Exception as e:
        print(f"Error in read_orders: {e}")
        import traceback
        traceback.print_exc()
        # Return empty list instead of error to prevent frontend from breaking
        return []

@router.get("/{order_id}", response_model=OrderResponse)
def read_order(
    order_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get a specific order"""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Check permissions
    if not current_user.is_admin and order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    return order

@router.put("/{order_id}", response_model=OrderResponse)
def update_order(
    order_id: int,
    order_update: OrderUpdate,
    current_user: User = Depends(get_current_admin_user),
    db: Session = Depends(get_db)
):
    """Update order status (admin only)"""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Update order fields
    update_data = order_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    
    db.commit()
    db.refresh(order)
    return order

@router.post("/{order_id}/khqr-payment", response_model=KHQRPaymentResponse)
def create_khqr_payment(
    order_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Generate KHQR QR code for order payment"""
    # Get order
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Check permissions
    if order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    # Check if order is pending
    if order.status != OrderStatus.PENDING:
        raise HTTPException(status_code=400, detail="Order cannot be paid for")
    
    # Generate KHQR QR code
    khqr_result = generate_khqr_qr_code(order.total_amount, order.id, current_user.id)
    
    if khqr_result["success"]:
        # Update order with KHQR transaction ID
        order.khqr_transaction_id = khqr_result["transaction_id"]
        order.payment_method = "khqr"
        db.commit()
        
        return KHQRPaymentResponse(
            success=True,
            khqr_data=khqr_result["khqr_data"],
            qr_code_url=khqr_result["qr_code_url"],
            transaction_id=khqr_result["transaction_id"],
            message="KHQR QR code generated successfully"
        )
    else:
        return KHQRPaymentResponse(
            success=False,
            message=khqr_result["message"]
        )

@router.post("/{order_id}/verify-khqr-payment")
def verify_khqr_payment_status(
    order_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Verify KHQR payment status"""
    # Get order
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    # Check permissions
    if order.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not enough permissions")
    
    if not order.khqr_transaction_id:
        raise HTTPException(status_code=400, detail="No KHQR transaction found")
    
    # Verify payment (mock implementation)
    verification_result = verify_khqr_payment(order.khqr_transaction_id)
    
    if verification_result["success"] and verification_result["status"] == "paid":
        # Update order status
        order.payment_status = PaymentStatus.PAID
        order.status = OrderStatus.CONFIRMED
        db.commit()
        
        return {"success": True, "message": "Payment verified successfully"}
    else:
        return {"success": False, "message": "Payment not verified"}
