"""merge patronymic

Revision ID: d9b120ae4e79
Revises: 5f2b37e9e516, d125e532e478
Create Date: 2025-03-10 15:43:01.076696

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd9b120ae4e79'
down_revision: Union[str, None] = ('5f2b37e9e516', 'd125e532e478')
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    pass


def downgrade() -> None:
    pass
