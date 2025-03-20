from marshmallow import Schema, fields, post_load, validate, validates, ValidationError
from .models import Client, Parking, ClientParking, get_clients_in_parking, get_client_in_client_table


class ClientSchema(Schema):
    id = fields.Integer(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    surname = fields.Str(required=True, validate=validate.Length(min=1, max=50))
    credit_card = fields.Str(validate=validate.Length(min=1, max=50))
    car_number = fields.Str(validate=validate.Length(min=1, max=10))

    @post_load
    def create_client(self, data: dict, **kwargs) -> Client:
        return Client(**data)


class ParkingSchema(Schema):
    id = fields.Integer(dump_only=True)
    address = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    opened = fields.Boolean()
    count_places = fields.Integer(required=True, validate=validate.Range(min=1))

    @post_load
    def create_parking(self, data: dict, **kwargs) -> Parking:
        return Parking(**data)


class ParkingInSchema(Schema):
    id = fields.Integer(dump_only=True)
    client_id = fields.Integer(required=True)
    parking_id = fields.Integer(required=True)

    @validates('client_id')
    def validate_client_id(self, client_id: int) -> None:
        if get_clients_in_parking(client_id) is not None:
            raise ValidationError(
                'Client with id "{client_id}" already in the parking, '
                'please use a different id.'.format(client_id=client_id)
            )

    @validates('client_id')
    def validate_client_id(self, client_id: int) -> None:
        if get_client_in_client_table(client_id) is None:
            raise ValidationError(
                'Client with id "{client_id}" does not exist in the DB'.format(client_id=client_id)
            )

    @post_load
    def create_parking(self, data: dict, **kwargs) -> ClientParking:
        return ClientParking(**data)


class ParkingOutSchema(Schema):
    id = fields.Integer(dump_only=True)
    client_id = fields.Integer(required=True)
    parking_id = fields.Integer(required=True)

    @post_load
    def create_parking(self, data: dict, **kwargs) -> ClientParking:
        return ClientParking(**data)
