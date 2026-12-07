"""Shared Pydantic v2 schemas for Cloud Swarm Hub."""

from __future__ import annotations

from typing import Literal
from pydantic import BaseModel, Field

ProviderType = Literal["antigravity", "gemini", "muse", "claude", "gpt", "custom"]
TierType = Literal["high", "medium", "fast"]
RoleType = Literal["coordinator", "coder", "verifier"]
RequestedRoleType = Literal["auto", "coordinator", "coder", "verifier"]
NodeStatus = Literal["working", "sleeping", "quota_exhausted", "offline"]
TransportMode = Literal["git_branch", "bundle"]
DifficultyType = Literal["low", "medium", "high"]
TaskKind = Literal["architecture", "feature", "bugfix", "refactor", "test", "docs", "review"]
TaskStatus = Literal["pending", "assigned", "in_progress", "review", "done", "failed"]
GoalStatus = Literal["active", "completed", "paused"]
MessageKind = Literal["chat", "handoff", "system", "feedback", "question"]
RoutingPolicy = Literal["save_ag", "balanced", "all_hands"]
FileAction = Literal["create", "update", "delete"]


class NodeRegisterRequest(BaseModel):
    id: str = Field(..., min_length=2, max_length=64, pattern=r"^[a-zA-Z0-9][a-zA-Z0-9._-]*$")
    name: str | None = Field(default=None, max_length=100)
    provider: ProviderType = "antigravity"
    tier: TierType = "high"
    role: RequestedRoleType = "auto"
    transport: TransportMode | None = None
    max_slots: int = Field(default=1, ge=1, le=20)
    capabilities: list[str] = Field(default_factory=list)


class NodeRecord(BaseModel):
    id: str
    name: str
    provider: ProviderType
    tier: TierType
    role: RoleType
    transport: TransportMode
    status: NodeStatus
    max_slots: int
    active_slots: int
    capabilities: list[str]
    last_seen: str
    created_at: str


class HeartbeatRequest(BaseModel):
    status: NodeStatus | None = None
    extend_lease: bool = True


class QuotaExhaustedRequest(BaseModel):
    reason: str = "quota_exhausted"


class GoalCreateRequest(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    description: str = Field(..., min_length=2, max_length=20000)
    repo_url: str | None = Field(default=None, max_length=500)


class GoalRecord(BaseModel):
    id: str
    title: str
    description: str
    repo_url: str | None = None
    status: GoalStatus
    current_wave: int
    created_at: str
    updated_at: str


class TaskCreateItem(BaseModel):
    title: str = Field(..., min_length=2, max_length=200)
    description: str = Field(..., min_length=2, max_length=20000)
    difficulty: DifficultyType = "medium"
    kind: TaskKind = "feature"
    wave: int = Field(default=1, ge=0, le=100)
    owned_paths: list[str] = Field(default_factory=list)
    depends_on: list[str] = Field(default_factory=list)
    preferred_provider: ProviderType | None = None
    acceptance_criteria: str | None = None


class TaskBulkCreateRequest(BaseModel):
    goal_id: str
    created_by: str
    tasks: list[TaskCreateItem] = Field(..., min_length=1, max_length=100)


class TaskUpdateRequest(BaseModel):
    status: TaskStatus | None = None
    branch_name: str | None = Field(default=None, max_length=200)
    result_summary: str | None = Field(default=None, max_length=10000)
    feedback: str | None = Field(default=None, max_length=10000)
    assigned_to: str | None = None


class TaskRecord(BaseModel):
    id: str
    goal_id: str
    title: str
    description: str
    difficulty: DifficultyType
    kind: TaskKind
    wave: int
    status: TaskStatus
    owned_paths: list[str]
    depends_on: list[str]
    preferred_provider: ProviderType | None
    acceptance_criteria: str | None
    assigned_to: str | None
    branch_name: str | None
    result_summary: str | None
    feedback: str | None
    lease_expires_at: str | None
    created_by: str
    created_at: str
    updated_at: str


class BundleFile(BaseModel):
    path: str = Field(..., min_length=1, max_length=500)
    action: FileAction = "update"
    content: str = ""


class BundleSubmissionRequest(BaseModel):
    agent_id: str = Field(..., min_length=2, max_length=64)
    task_ids: list[str] = Field(..., min_length=1, max_length=50)
    summary: str = Field(..., min_length=2, max_length=10000)
    test_command: str | None = Field(default=None, max_length=500)
    test_output: str | None = Field(default=None, max_length=20000)
    files: list[BundleFile] = Field(default_factory=list)
    board_message: str | None = Field(default=None, max_length=4000)


class BundleRecord(BaseModel):
    id: str
    agent_id: str
    task_ids: list[str]
    summary: str
    branch_name: str | None
    pushed: bool
    syntax_ok: bool
    syntax_errors: list[str]
    file_count: int
    test_command: str | None
    test_output: str | None
    created_at: str


class BoardMessageCreateRequest(BaseModel):
    sender_id: str = Field(..., min_length=1, max_length=64)
    recipient_id: str | None = Field(default=None, max_length=64)
    kind: MessageKind = "chat"
    content: str = Field(..., min_length=1, max_length=10000)


class BoardMessageRecord(BaseModel):
    id: str
    sender_id: str
    recipient_id: str | None
    mentions: list[str]
    kind: MessageKind
    content: str
    created_at: str


class RoleSwapRequest(BaseModel):
    node_a: str
    node_b: str | None = None
    new_role: RoleType | None = None


class PolicyUpdateRequest(BaseModel):
    routing_policy: RoutingPolicy


class WorkspaceSnapshot(BaseModel):
    base_branch: str
    commit_sha: str | None
    files: dict[str, str]
    truncated: bool = False


class NextWorkResponse(BaseModel):
    agent_id: str
    role: RoleType
    routing_policy: RoutingPolicy
    actionable: bool
    reason: str
    goal: GoalRecord | None = None
    tasks: list[TaskRecord] = Field(default_factory=list)
    review_tasks: list[TaskRecord] = Field(default_factory=list)
    messages: list[BoardMessageRecord] = Field(default_factory=list)
    workspace: WorkspaceSnapshot | None = None
    roster: list[NodeRecord] = Field(default_factory=list)
