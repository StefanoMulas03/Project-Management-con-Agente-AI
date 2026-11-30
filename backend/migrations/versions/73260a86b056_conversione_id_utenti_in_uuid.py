"""Conversione ID utenti in UUID

Revision ID: 73260a86b056
Revises: 9de2bad0f3ed
Create Date: 2026-11-30 01:04:57.759446

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '73260a86b056'
down_revision: Union[str, Sequence[str], None] = '9de2bad0f3ed'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.drop_constraint("users_pkey", "users", type_="primary")

    op.drop_column("users", "id")

    op.add_column(
        "users",
        sa.Column(
            "id",
            sa.Uuid(),
            server_default=sa.text("gen_random_uuid()"),
            nullable=False
        )
    )

    op.create_primary_key("users_pkey", "users", ["id"])


def downgrade() -> None:
    op.drop_constraint("users_pkey", "users", type_="primary")
    op.drop_column("users", "id")
    op.add_column(
        "users",
        sa.Column(
            "id",
            sa.Integer(),
            sa.Identity(),
            nullable=False
        )
    )
    op.create_primary_key("users_pkey", "users", ["id"])
