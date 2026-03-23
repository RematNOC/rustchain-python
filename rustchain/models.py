from pydantic import BaseModel, Field
from typing import List, Optional

class HealthResponse(BaseModel):
    ok: bool
    version: str
    uptime_s: int
    db_rw: bool
    tip_age_slots: int
    backup_age_hours: float

class EpochResponse(BaseModel):
    epoch: int
    slot: int
    blocks_per_epoch: int
    enrolled_miners: int
    epoch_pot: float
    total_supply_rtc: int

class MinerResponse(BaseModel):
    miner: str
    hardware_type: str
    device_arch: str
    device_family: str
    antiquity_multiplier: float
    entropy_score: float
    last_attest: Optional[int] = None
    first_attest: Optional[int] = None

class BalanceResponse(BaseModel):
    wallet_id: str
    balance: float
    staked: Optional[float] = 0.0

class AttestationResponse(BaseModel):
    miner_id: str
    is_active: bool
    last_attestation_slot: int
    reputation: float
