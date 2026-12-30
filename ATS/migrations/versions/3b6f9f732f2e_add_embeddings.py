"""add embeddings

Revision ID: 3b6f9f732f2e
Revises: cf53075d82e8
Create Date: 2026-12-28 14:18:43.383725

"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op
from pgvector.sqlalchemy import Vector

# revision identifiers, used by Alembic.
revision: str = "3b6f9f732f2e"
down_revision: Union[str, Sequence[str], None] = "cf53075d82e8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    # Enable PostgreSQL's vector extension.
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")

    # Add 384-dimensional embedding columns.
    op.add_column(
        "candidates",
        sa.Column("embedding", Vector(384), nullable=True),
    )
    op.add_column(
        "jobs",
        sa.Column("embedding", Vector(384), nullable=True),
    )


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("jobs", "embedding")
    op.drop_column("candidates", "embedding")
