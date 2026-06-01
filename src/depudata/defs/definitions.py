import dagster as dg
from depudata.defs.resources import SqlAlchemyResource


@dg.definitions
def resources():
    return dg.Definitions(
        resources={
            "mysql_engine": SqlAlchemyResource(
                connection_string=dg.EnvVar("MARIADB_CONNECTION_STRING")
            )
        }
    )
