# main.py
from pydantic import BaseModel, EmailStr, field_validator, ValidationError

# -----------------------------
#  Définition du model
# -----------------------------
class User(BaseModel):
    name: str
    email: EmailStr          # Vérifie que l'email est correct
    account_id: int          # Doit être un entier positif

    # -----------------------------
    #  Validation personnalisée
    # -----------------------------
    @field_validator("account_id")
    def validate_account_id(cls, value):
        if value <= 0:
            raise ValueError(f"account_id must be positif: {value}")
        return value

# -----------------------------
# Exemple user correct
# -----------------------------
user1 = User(
    name="Ali",
    email="ali@gmail.com",
    account_id=1234
)
#email incorrect
user = User(name="Ali",email=ali.account_id=1234)
print(user)

# -----------------------------
# Exemple user incorrect
# -----------------------------
    user = User(
        name="Ali",
        email="ali",       # email incorrect
        account_id=-12     #  numéro négatif
    )
print(user)

# -----------------------------
# Sérialisation JSON
# -----------------------------
# Convertir l'objet valide en JSON string
user_json_str = user.model_dump_json()
print("user  en JSON string :")
print(user_json_str)
print()

# Convertir l'objet valide en dictionnaire Python
user_dict = user.model_dump()
print("user en dict :")
print(user_dict)
print()

# Convertir une JSON string en model Pydantic
json_str = '{"name":"Ali","email":"ali@gmail.com","account_id":1234}'
user = user.parse_obj(json_str)
print("user depuis JSON :")
print(user_from_json)