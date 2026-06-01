from dagster import ScheduleDefinition
from .jobs import deputados_job

contratos_schedule = ScheduleDefinition(
    name="deputados_schedule",
    job=deputados_job,
    cron_schedule="0 6 * * 1-5",
    execution_timezone="America/Sao_Paulo",
)
