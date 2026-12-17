from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from config.database import get_db
from schemas.order_schema import (
    OrderCreate,
    OrderItemNotesUpdate,
    OrderBulkNotesUpdate,
    AdminOrderCreate,
    AdminOrderUpdate,
    OrderStatusUpdate,
    OrderPaymentStatusUpdate,
)
from services.order_services import (
    createOrder,
    adminCreateOrder,
    adminGetOrders,
    adminUpdateOrder,
    getMyOrders,
    getOrderById,
    updateOrderStatus,
    updateOrderPaymentStatus,
    updateOrderItemNotes,
    updateOrderNotesBulk,
    cancelOrder,
)

from dependencies.auth_dependencies import get_current_user, require_roles
from models.user_model import User

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/createOrder")
def create_order(
    data: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return createOrder(data, db, current_user)


@router.post("/adminCreateOrder")
def admin_create_order(
    data: AdminOrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("employee", "admin")),
):
    return adminCreateOrder(data, db)


@router.put("/adminUpdateOrder/{order_id}")
def admin_update_order(
    order_id: str,
    data: AdminOrderUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("employee", "admin")),
):
    return adminUpdateOrder(order_id, data, db)


@router.get("/adminGetOrders")
def admin_get_orders(
    page: int = 1,
    limit: int = 10,
    status: str | None = None,
    order_type: str | None = None,
    order_source: str | None = None,
    sort: str = "newest",
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("employee", "admin")),
):
    return adminGetOrders(db, page, limit, status, order_type, order_source, sort)


@router.get("/getMyOrders")
def get_my_orders(
    page: int = 1,
    limit: int = 10,
    status: str | None = None,
    sort: str = "newest",
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return getMyOrders(current_user.id, db, page, limit, status, sort)


@router.get("/getOrderById/{order_id}")
def get_order_by_id(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return getOrderById(order_id, db, current_user)


@router.put("/updateOrderStatus/{order_id}")
def update_order_status(
    order_id: str,
    data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("employee", "admin")),
):
    return updateOrderStatus(order_id, data.status, db)


@router.put("/updateOrderPaymentStatus/{order_id}")
def update_order_payment_status(
    order_id: str,
    data: OrderPaymentStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("employee", "admin")),
):
    return updateOrderPaymentStatus(order_id, data.payment_status, db)


@router.put("/updateOrderItemNotes/{order_id}/{item_id}/{unit_number}")
def update_order_item_notes(
    order_id: str,
    item_id: str,
    unit_number: int,
    data: OrderItemNotesUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return updateOrderItemNotes(
        order_id, item_id, unit_number, data.notes, db, current_user
    )


@router.put("/updateOrderNotesBulk/{order_id}")
def update_order_notes_bulk(
    order_id: str,
    data: OrderBulkNotesUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return updateOrderNotesBulk(order_id, data, db, current_user)


@router.put("/cancelOrder/{order_id}")
def cancel_order(
    order_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_roles("customer")),
):
    return cancelOrder(order_id, db, current_user)
