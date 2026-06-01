import dagster as dg

from depudata.io_managers.pandas_parquet_io_mager import pandas_parquet_io_manager
from depudata.defs.deputados.resources import CamaraAPIResource


@dg.definitions
def resources():
    return dg.Definitions(
        resources={
            "camara_api_resource": CamaraAPIResource(
                api_url=dg.EnvVar("CAMARA_API_URL")
            ),
            "io_manager": pandas_parquet_io_manager,
        }
    )
