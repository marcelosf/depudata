import dagster as dg
import pandas as pd

from . import resources


@dg.asset(kinds={"python", "pandas"})
def depudata_deputados_raw(
    context: dg.AssetExecutionContext, camara_api_resource: resources.CamaraAPIResource
) -> pd.DataFrame:
    context.log.info("Extracting daputados data")
    deputados_raw_data = camara_api_resource.get_deputados(context=context)
    deputados_raw_df = pd.DataFrame(deputados_raw_data["dados"])
    return deputados_raw_df
