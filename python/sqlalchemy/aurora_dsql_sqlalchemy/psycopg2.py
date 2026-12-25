# Copyright Amazon.com, Inc. or its affiliates. All Rights Reserved.
# SPDX-License-Identifier: Apache-2.0

from collections.abc import Sequence
from typing import Any, cast

from sqlalchemy.dialects.postgresql.psycopg2 import PGDialect_psycopg2
from sqlalchemy.engine.interfaces import DBAPIModule, IsolationLevel

from .base import AuroraDSQLDialect


class AuroraDSQLDialect_psycopg2(PGDialect_psycopg2, AuroraDSQLDialect):
    driver = "psycopg2"  # driver name
    supports_statement_cache = True

    @classmethod
    def import_dbapi(cls) -> DBAPIModule:  # pyright: ignore[reportIncompatibleMethodOverride]
        return cast(DBAPIModule, super().import_dbapi())

    # The overrides below resolve a parameter name mismatch between the bases.
    def detect_autocommit_setting(self, dbapi_conn: Any) -> bool:  # pyright: ignore[reportIncompatibleMethodOverride]
        return bool(super().detect_autocommit_setting(dbapi_connection=dbapi_conn))

    def get_isolation_level_values(  # pyright: ignore[reportIncompatibleMethodOverride]
        self, dbapi_conn: Any
    ) -> Sequence[IsolationLevel]:
        levels: Sequence[IsolationLevel] = super().get_isolation_level_values(
            dbapi_connection=dbapi_conn
        )
        return levels
