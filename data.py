"""Typed loaders for the interview dataset.

Each loader returns dataclass instances so the candidate doesn't waste time
parsing JSON. The dataset is small enough to fit comfortably in memory.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"


@dataclass
class Account:
    id: str
    name: str
    industry: str
    arr_usd: int
    renewal_date: str
    ae: str
    primary_contact_name: str
    primary_contact_role: str
    primary_contact_email: str
    notes: str


@dataclass
class Email:
    id: str
    account_id: str
    sent_at: str
    direction: str
    from_addr: str
    to_addr: str
    subject: str
    body: str


@dataclass
class CallNote:
    id: str
    account_id: str
    call_date: str
    attendees: list[str]
    summary: str
    full_notes: str


@dataclass
class Ticket:
    id: str
    account_id: str
    opened_at: str
    closed_at: str | None
    priority: str
    subject: str
    description: str
    status: str


def load_accounts() -> list[Account]:
    return [Account(**row) for row in _load_json("accounts.json")]


def load_emails() -> list[Email]:
    return [Email(**row) for row in _load_json("emails.json")]


def load_call_notes() -> list[CallNote]:
    return [CallNote(**row) for row in _load_json("call_notes.json")]


def load_tickets() -> list[Ticket]:
    return [Ticket(**row) for row in _load_json("tickets.json")]


def _load_json(name: str):
    with open(DATA_DIR / name) as f:
        return json.load(f)
