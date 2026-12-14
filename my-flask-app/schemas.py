from marshmallow import Schema, fields, validate

class ClothesSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=64))
    brand = fields.Str(required=True, validate=validate.Length(min=1, max=64))
    size = fields.Str(required=True, validate=validate.Length(min=1, max=8))
    color = fields.Str(required=True, validate=validate.Length(min=1, max=32))
    price = fields.Decimal(
        required=True, places=2, as_string=True,
        validate=validate.Range(min=0),
    )

clothes_schema = ClothesSchema()
clothes_list_schema = ClothesSchema(many=True)

class ClothesUpdateSchema(Schema):
    name = fields.Str(validate=validate.Length(min=1, max=64))
    brand = fields.Str(validate=validate.Length(min=1, max=64))
    size = fields.Str(validate=validate.Length(min=1, max=8))
    color = fields.Str(validate=validate.Length(min=1, max=32))
    price = fields.Decimal(places=2, as_string=True, validate=validate.Range(min=0))