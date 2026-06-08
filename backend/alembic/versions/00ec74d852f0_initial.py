"""initial

Revision ID: 00ec74d852f0
Revises: 
Create Date: 2026-06-08 23:01:41.213024
"""
from typing import Sequence, Union
from alembic import op
import sqlalchemy as sa
from pgvector.sqlalchemy import Vector

revision: str = '00ec74d852f0'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.execute('CREATE EXTENSION IF NOT EXISTS vector')

    op.create_table(
        'users',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('email', sa.String(255), nullable=False),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('hashed_password', sa.String(255), nullable=True),
        sa.Column('is_active', sa.Boolean(), server_default='true'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.func.now()),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('email'),
    )

    op.create_table(
        'targets',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('gene_symbol', sa.String(50), nullable=True),
        sa.Column('protein_class', sa.String(100), nullable=True),
        sa.Column('aliases', sa.JSON(), nullable=True),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('uniprot_id', sa.String(50), nullable=True),
        sa.Column('cancer_types', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('ix_targets_name', 'targets', ['name'])
    op.create_index('ix_targets_gene_symbol', 'targets', ['gene_symbol'])

    op.create_table(
        'theranostic_pairs',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('target_id', sa.UUID(), nullable=False),
        sa.Column('diagnostic_isotope', sa.String(50), nullable=False),
        sa.Column('therapeutic_isotope', sa.String(50), nullable=False),
        sa.Column('chelator', sa.String(100), nullable=True),
        sa.Column('linker_strategy', sa.String(255), nullable=True),
        sa.Column('clinical_trial_phase', sa.String(50), nullable=True),
        sa.Column('evidence_score', sa.Float(), server_default='0'),
        sa.Column('known_agents', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['target_id'], ['targets.id']),
    )

    op.create_table(
        'chelators',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('name', sa.String(255), nullable=False),
        sa.Column('smiles', sa.Text(), nullable=False),
        sa.Column('mol_formula', sa.String(100), nullable=True),
        sa.Column('donor_atoms', sa.Integer(), nullable=True),
        sa.Column('denticity', sa.Integer(), nullable=True),
        sa.Column('compatible_isotopes', sa.JSON(), nullable=True),
        sa.Column('log_p', sa.Float(), nullable=True),
        sa.Column('mw', sa.Float(), nullable=True),
        sa.Column('synthetic_accessibility_score', sa.Float(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.PrimaryKeyConstraint('id'),
    )
    op.create_index('ix_chelators_name', 'chelators', ['name'])

    op.create_table(
        'literature_entries',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('title', sa.String(500), nullable=False),
        sa.Column('authors', sa.JSON(), nullable=True),
        sa.Column('journal', sa.String(255), nullable=True),
        sa.Column('year', sa.Integer(), nullable=True),
        sa.Column('doi', sa.String(255), nullable=True),
        sa.Column('url', sa.Text(), nullable=True),
        sa.Column('abstract', sa.Text(), nullable=True),
        sa.Column('key_findings', sa.Text(), nullable=True),
        sa.Column('extracted_entities', sa.JSON(), nullable=True),
        sa.Column('embedding', Vector(384), nullable=True),
        sa.Column('tags', sa.JSON(), nullable=True),
        sa.Column('source', sa.String(50), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.PrimaryKeyConstraint('id'),
    )

    op.create_table(
        'blueprints',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('workflow_id', sa.UUID(), nullable=False),
        sa.Column('report_markdown', sa.Text(), nullable=True),
        sa.Column('report_pdf_url', sa.String(500), nullable=True),
        sa.Column('vault_log_path', sa.String(500), nullable=True),
        sa.Column('is_published', sa.Boolean(), server_default='false'),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.PrimaryKeyConstraint('id'),
    )

    op.create_table(
        'workflows',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('user_id', sa.UUID(), nullable=True),
        sa.Column('status', sa.String(50), server_default='DRAFT'),
        sa.Column('target_id', sa.UUID(), nullable=True),
        sa.Column('literature_ids', sa.JSON(), nullable=True),
        sa.Column('chelator_ids', sa.JSON(), nullable=True),
        sa.Column('repurpose_candidates', sa.JSON(), nullable=True),
        sa.Column('synthesis_routes', sa.JSON(), nullable=True),
        sa.Column('blueprint_id', sa.UUID(), nullable=True),
        sa.Column('state_data', sa.JSON(), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.Column('updated_at', sa.DateTime(timezone=True), onupdate=sa.func.now()),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['user_id'], ['users.id']),
        sa.ForeignKeyConstraint(['target_id'], ['targets.id']),
    )

    op.create_foreign_key(
        'fk_workflows_blueprint',
        'workflows', 'blueprints',
        ['blueprint_id'], ['id'],
    )

    op.create_table(
        'research_logs',
        sa.Column('id', sa.UUID(), nullable=False),
        sa.Column('module', sa.String(100), nullable=False),
        sa.Column('workflow_id', sa.UUID(), nullable=True),
        sa.Column('content', sa.Text(), nullable=True),
        sa.Column('vault_path', sa.String(500), nullable=True),
        sa.Column('created_at', sa.DateTime(timezone=True), server_default=sa.func.now()),
        sa.PrimaryKeyConstraint('id'),
        sa.ForeignKeyConstraint(['workflow_id'], ['workflows.id']),
    )


def downgrade() -> None:
    op.drop_table('research_logs')
    op.drop_constraint('fk_workflows_blueprint', 'workflows', type_='foreignkey')
    op.drop_table('workflows')
    op.drop_table('blueprints')
    op.drop_table('literature_entries')
    op.drop_table('chelators')
    op.drop_index('ix_chelators_name')
    op.drop_table('theranostic_pairs')
    op.drop_table('targets')
    op.drop_index('ix_targets_name')
    op.drop_index('ix_targets_gene_symbol')
    op.drop_table('users')
    op.execute('DROP EXTENSION IF EXISTS vector')
