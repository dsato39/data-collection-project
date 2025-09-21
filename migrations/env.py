import os
from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

# Configurações do Alembic
config = context.config

# Configurar a URL de conexão dinamicamente
connection_string = (
    f"postgresql://{os.getenv('SUPABASEDBUSER')}:"
    f"{os.getenv('SUPABASEDBPASSWORD')}@"
    f"{os.getenv('SUPABASEDBHOST')}:"
    f"{os.getenv('SUPABASEDBPORT')}/"
    f"{os.getenv('SUPABASEDBNAME')}"
)
config.set_main_option('sqlalchemy.url', connection_string)

# Configurações de log
fileConfig(config.config_file_name)

# Importar modelos
from src.database.models.ibge_model import Base
target_metadata = Base.metadata

def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection, 
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
