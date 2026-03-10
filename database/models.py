from sqlalchemy import Table, String, Integer, Column, MetaData

metadata_obj = MetaData()


users_table = Table(
    "users",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("telegram_id", String, unique=True),
)
