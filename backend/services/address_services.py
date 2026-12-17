from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from models.user_model import User
from models.address_model import Address


def createAddress(current_user: User, data, db):
    try:
        newAddress = Address()

        if data.label is not None:
            newAddress.label = data.label

        if data.street is not None:
            newAddress.street = data.street

        if data.street_number is not None:
            newAddress.street_number = data.street_number

        if data.details is not None:
            newAddress.details = data.details

        if data.neighborhood is not None:
            newAddress.neighborhood = data.neighborhood

        if data.latitude is not None:
            newAddress.latitude = data.latitude

        if data.longitude is not None:
            newAddress.longitude = data.longitude

        if data.location_url is not None:
            newAddress.location_url = data.location_url

        if data.is_default is not None:

            if data.is_default:
                (
                    db.query(Address)
                    .filter(
                        Address.user_id == current_user.id, Address.is_default == True
                    )
                    .update({"is_default": False}, synchronize_session=False)
                )

            newAddress.is_default = data.is_default

        newAddress.user_id = current_user.id

        db.add(newAddress)
        db.commit()
        db.refresh(newAddress)

        return {"message": "Dirección creada correctamente", "address": newAddress}

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al crear la direccion")


def getAddresses(current_user: User, db):
    try:
        addresses = db.query(Address).filter(Address.user_id == current_user.id).all()

        return addresses

    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al obtener las direcciones")

    except SQLAlchemyError:
        raise HTTPException(status_code=500, detail="Error al obtener las direcciones")


def updateAddress(current_user: User, idAddress, data, db):
    try:
        # Buscar dirección y verificar que pertenezca al usuario autenticado
        address = (
            db.query(Address)
            .filter(Address.id == idAddress, Address.user_id == current_user.id)
            .first()
        )

        if not address:
            raise HTTPException(status_code=404, detail="Dirección no encontrada")

        # Actualizaciones parciales
        if data.label is not None:
            address.label = data.label

        if data.street is not None:
            address.street = data.street

        if data.street_number is not None:
            address.street_number = data.street_number

        if data.details is not None:
            address.details = data.details

        if data.neighborhood is not None:
            address.neighborhood = data.neighborhood

        if data.latitude is not None:
            address.latitude = data.latitude

        if data.longitude is not None:
            address.longitude = data.longitude

        if "location_url" in data.model_fields_set:
            address.location_url = (
                data.location_url.strip()
                if data.location_url and data.location_url.strip()
                else None
            )

        if data.is_default is not None:
            if data.is_default:
                (
                    db.query(Address)
                    .filter(
                        Address.user_id == current_user.id,
                        Address.id != idAddress,
                        Address.is_default == True,
                    )
                    .update({"is_default": False}, synchronize_session=False)
                )

            address.is_default = data.is_default

        db.commit()
        db.refresh(address)

        return {"message": "Dirección actualizada correctamente", "address": address}

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al actualizar la dirección")


def deleteAddress(idAddress, db, current_user: User):
    try:
        address = (
            db.query(Address)
            .filter(Address.id == idAddress, Address.user_id == current_user.id)
            .first()
        )

        if not address:
            raise HTTPException(status_code=404, detail="Dirección no encontrada")

        db.delete(address)
        db.commit()

        return {"details": "Dirección eliminada correctamente"}

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Error al eliminar la dirección")
