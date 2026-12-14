from flask import Flask
from flask.views import MethodView
from flask_marshmallow import Marshmallow
from flask_smorest import Api, Blueprint
from schemas import ClothesSchema
from db import db
from models.clothes import Clothes

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
app.config["API_TITLE"] = "Clothes API"
app.config["API_VERSION"] = "v1"
app.config["OPENAPI_VERSION"] = "3.0.3"
app.config["OPENAPI_URL_PREFIX"] = "/"
app.config["OPENAPI_SWAGGER_UI_PATH"] = "/swagger-ui"
app.config["OPENAPI_SWAGGER_UI_URL"] = "https://cdn.jsdelivr.net/npm/swagger-ui-dist/"
ma = Marshmallow(app)
db.init_app(app)
api = Api(app)

blp = Blueprint("clothes", __name__, description="Операції з одягом")

with app.app_context():
    db.create_all()

@blp.route("/clothes")
class ClothesList(MethodView):
    @blp.response(200, ClothesSchema(many=True))
    def get(self):
        return db.session.scalars(db.select(Clothes).order_by(Clothes.id)).all()

    @blp.arguments(ClothesSchema)
    @blp.response(201, ClothesSchema)
    def post(self, data):
        clothes = Clothes(**data)
        db.session.add(clothes)
        db.session.commit()
        return clothes

@blp.route("/clothes/<int:pk>")
class ClothesItem(MethodView):
    @blp.response(200, ClothesSchema)
    def get(self, pk):
        return db.get_or_404(Clothes, pk)

    @blp.arguments(ClothesSchema)
    @blp.response(200, ClothesSchema)
    def put(self, data, pk):
        clothes = db.get_or_404(Clothes, pk)
        for key, value in data.items():
            setattr(clothes, key, value)
        db.session.commit()
        return clothes

    @blp.arguments(ClothesSchema(partial=True))
    @blp.response(200, ClothesSchema)
    def patch(self, data, pk):
        clothes = db.get_or_404(Clothes, pk)
        for key, value in data.items():
            setattr(clothes, key, value)
        db.session.commit()
        return clothes

    @blp.response(204)
    def delete(self, pk):
        clothes = db.get_or_404(Clothes, pk)
        db.session.delete(clothes)
        db.session.commit()

api.register_blueprint(blp)

