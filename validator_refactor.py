import logging
from abc import ABC, abstractmethod
from typing import Dict, Any, List

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)
LOGGER = logging.getLogger("RegistrationValidation")


class Validator(ABC):
    """Interface/abstraksi untuk aturan validasi registrasi mahasiswa."""

    @abstractmethod
    def validate(self, student: Dict[str, Any]) -> bool:
        """Memvalidasi data mahasiswa.

        Args:
            student (Dict[str, Any]): Data mahasiswa.

        Returns:
            bool: True jika valid, False jika gagal.
        """
        raise NotImplementedError


class SKSValidator(Validator):
    """Validator untuk mengecek minimal SKS."""

    def validate(self, student: Dict[str, Any]) -> bool:
        sks = student.get("sks", 0)
        LOGGER.info("Cek SKS mahasiswa: %s", sks)

        if sks < 20:
            LOGGER.warning("SKS kurang dari 20")
            return False
        return True


class PrasyaratValidator(Validator):
    """Validator untuk mengecek prasyarat."""

    def validate(self, student: Dict[str, Any]) -> bool:
        prasyarat = student.get("prasyarat", False)
        LOGGER.info("Cek prasyarat: %s", prasyarat)

        if not prasyarat:
            LOGGER.warning("Prasyarat belum terpenuhi")
            return False
        return True


class ValidatorManager:
    """Manager untuk menjalankan semua validator."""

    def __init__(self, validators: List[Validator]):
        self.validators = validators

    def validate(self, student: Dict[str, Any]) -> bool:
        LOGGER.info("Memulai validasi")
        for validator in self.validators:
            if not validator.validate(student):
                LOGGER.warning("Validasi gagal")
                return False
        LOGGER.info("Validasi berhasil")
        return True


if __name__ == "__main__":
    student = {"sks": 22, "prasyarat": True}
    validators = [SKSValidator(), PrasyaratValidator()]
    manager = ValidatorManager(validators)
    LOGGER.info("HASIL AKHIR: %s", manager.validate(student))
