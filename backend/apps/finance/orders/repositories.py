from apps.platform.core.repositories import BaseRepository

from .models import OrderSnapshot


class OrderRepository(BaseRepository[OrderSnapshot]):
    model = OrderSnapshot

    def next_ref(self, year: int) -> str:
        raise NotImplementedError   # TODO(server): MAK-{year}-{sequence} from one naming-series helper
