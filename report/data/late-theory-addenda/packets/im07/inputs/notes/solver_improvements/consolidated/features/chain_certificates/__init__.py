"""Explicit, bounded shared-product certificates; no automatic solve hook.

prepare() returns a proposal for an owning solver's guarded finalizer. verify()
replays detached proofs against the complete unchanged original expression model.
Neither function imports a solver, publishes a result, or changes a model.
"""
from ._scope import Refusal
from .products import Certificate, Preparation, prepare, verify
from .steady_chain import SteadyCertificate, prepare_steady_chain, verify_steady_chain

__all__ = ("Certificate", "Preparation", "Refusal", "prepare", "verify",
           "SteadyCertificate", "prepare_steady_chain", "verify_steady_chain")
