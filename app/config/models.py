from pydantic import BaseModel
from typing import Literal, Optional

class DBConfig(BaseModel):
    db_type: Literal["postgresql", "mysql", "sqlite"]
    host: str = "localhost"
    port: int = 5432
    user: str = "postgres"
    password: str = "password"
    db_name: str = "mydb"

    def get_connection_url(self) -> str:
        if self.db_type == "sqlite":
       
            return f"sqlite:///{self.db_name}.db"
        
        driver = "postgresql+psycopg2" if self.db_type == "postgresql" else "mysql+pymysql"
        
        return f"{driver}://{self.user}:{self.password}@{self.host}:{self.port}/{self.db_name}"