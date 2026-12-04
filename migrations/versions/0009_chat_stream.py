"""Store encrypted partial output for streaming chat requests."""
from alembic import op
import sqlalchemy as sa

revision = "0009"
down_revision = "0008"
branch_labels = None
depends_on = None


def upgrade():
    op.add_column("job_requests", sa.Column("stream_preview", sa.Text(), nullable=True))


def downgrade():
    op.drop_column("job_requests", "stream_preview")
