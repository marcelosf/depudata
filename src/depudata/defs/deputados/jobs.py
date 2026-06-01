import dagster as dg


from . import assets

deputados_job = dg.define_asset_job(
    name="deputados_job",
    selection=[
        assets.depudata_deputados_raw,
    ],
)
