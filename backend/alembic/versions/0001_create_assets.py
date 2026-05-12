"""create assets table"""

import sqlalchemy as sa

from alembic import op

revision = "0001_create_assets"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "assets",
        sa.Column("id", sa.String(length=100), primary_key=True),
        sa.Column("name", sa.String(length=200), nullable=False),
        sa.Column("owner", sa.String(length=200), nullable=False),
        sa.Column("status", sa.String(length=50), nullable=False),
    )


def downgrade() -> None:
    op.drop_table("assets")
