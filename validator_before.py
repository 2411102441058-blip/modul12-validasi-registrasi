import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(name)s - %(message)s"
)
LOGGER = logging.getLogger("BeforeRefactor")


class ValidatorManager:
    """Versi sebelum refactoring."""

    def validate(self, student):
        LOGGER.info("Mulai validasi")
        if student["sks"] < 20:
            LOGGER.warning("SKS kurang dari 20")
            return False
        if not student["prasyarat"]:
            LOGGER.warning("Prasyarat gagal")
            return False
        LOGGER.info("Validasi berhasil")
        return True


if __name__ == "__main__":
    student = {"sks": 18, "prasyarat": True}
    manager = ValidatorManager()
    LOGGER.info("HASIL AKHIR: %s", manager.validate(student))
