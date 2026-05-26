"""Apache Flink SQL Gateway REST API models."""

from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class _AliasedModel(BaseModel):
    """Base model that accepts both python field names and JSON aliases."""

    model_config = ConfigDict(populate_by_name=True)


class OpenSessionRequest(_AliasedModel):
    """Request to open a new session."""

    session_name: str | None = Field(default=None, alias="sessionName")
    properties: dict[str, str] = Field(default_factory=dict)


class OpenSessionResponse(_AliasedModel):
    """Response from opening a session."""

    session_handle: str = Field(alias="sessionHandle")


class ExecuteStatementRequest(_AliasedModel):
    """Request to execute a statement."""

    statement: str
    execution_timeout: int | None = Field(default=None, alias="executionTimeout")
    execution_config: dict[str, str] | None = Field(default=None, alias="executionConfig")


class ExecuteStatementResponse(_AliasedModel):
    """Response from executing a statement."""

    operation_handle: str = Field(alias="operationHandle")


class OperationStatus(BaseModel):
    """Status of an operation."""

    status: str  # INITIALIZED, PENDING, RUNNING, FINISHED, CANCELED, CLOSED, ERROR


class FetchResultsRequest(_AliasedModel):
    """Request to fetch results."""

    token: int = 0
    max_rows: int | None = Field(default=None, alias="maxRows")


class ColumnInfo(_AliasedModel):
    """Column information."""

    name: str
    logical_type: dict[str, Any] = Field(alias="logicalType")
    comment: str | None = None


class ResultSchema(BaseModel):
    """Result schema."""

    columns: list[ColumnInfo] = Field(default_factory=list)


class RowData(BaseModel):
    """Row data with optional changelog operation."""

    kind: str  # INSERT, UPDATE_BEFORE, UPDATE_AFTER, DELETE
    fields: list[Any]


class ResultSet(_AliasedModel):
    """Result set data."""

    result_type: str = Field(alias="resultType")  # PAYLOAD, EOS (end of stream)
    data: list[RowData] | None = None
    row_format: str | None = Field(default=None, alias="rowFormat")
    next_result_uri: str | None = Field(default=None, alias="nextResultUri")
    is_query_result: bool | None = Field(default=None, alias="isQueryResult")
    result_kind: str | None = Field(default=None, alias="resultKind")


class FetchResultsResponse(_AliasedModel):
    """Response from fetching results."""

    results: ResultSet
    result_type: str = Field(alias="resultType")
    next_result_uri: str | None = Field(default=None, alias="nextResultUri")


class GetOperationStatusResponse(BaseModel):
    """Response from getting operation status."""

    status: str  # INITIALIZED, PENDING, RUNNING, FINISHED, CANCELED, CLOSED, ERROR
