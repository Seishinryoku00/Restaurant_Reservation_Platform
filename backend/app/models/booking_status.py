import enum

class BookingStatus(enum.Enum):
    CONFERMATA = "Confermata"
    IN_ATTESA = "In attesa"
    COMPLETATA = "Completata"
    CANCELLATA = "Cancellata"