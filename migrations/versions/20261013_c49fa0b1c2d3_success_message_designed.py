# free signals: https://194-242-56-10.sslip.io/m/gh
"""Success desk: whether a message left in the designed layout or as a plain
email (app/success_auto.py)."""
import sqlalchemy as sa
from alembic import op

revision = "c49fa0b1c2d3"
down_revision = "b38e9fa0b1c2"
branch_labels = None
depends_on = None


def upgrade():
    if "designed" not in {c["name"] for c in sa.inspect(op.get_bind()).get_columns("success_messages")}:
        op.add_column("success_messages", sa.Column("designed", sa.Boolean(), nullable=True))


def downgrade():
    op.drop_column("success_messages", "designed")
