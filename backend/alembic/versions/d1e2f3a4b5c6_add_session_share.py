"""add session share token

Revision ID: d1e2f3a4b5c6
Revises: c5d6e7f8a9b0
Create Date: 2026-12-26

会话只读分享：memory_sessions 增加 share_token 与唯一约束。
"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = 'd1e2f3a4b5c6'
down_revision: Union[str, None] = 'c5d6e7f8a9b0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'memory_sessions',
        sa.Column('share_token', sa.String(length=64), nullable=False, server_default=''),
    )
    op.add_column(
        'memory_sessions',
        sa.Column('shared_at', sa.DateTime(timezone=True), nullable=True),
    )
    op.create_unique_constraint(
        'uq_memory_sessions_share_token', 'memory_sessions', ['share_token']
    )


def downgrade() -> None:
    op.drop_constraint('uq_memory_sessions_share_token', 'memory_sessions', type_='unique')
    op.drop_column('memory_sessions', 'shared_at')
    op.drop_column('memory_sessions', 'share_token')
