from typing import Generic, Type, TypeVar

from django.db.models import Model

from .exceptions import NotFoundError

M = TypeVar("M", bound=Model)


class BaseRepository(Generic[M]):
    """Services never write ORM queries; they ask a repository. Tests swap in fakes."""

    model: Type[M]

    def get(self, **filters) -> M:
        try:
            return self.model.objects.get(**filters)
        except self.model.DoesNotExist as exc:
            raise NotFoundError(f"{self.model.__name__} not found.") from exc

    def lock(self, pk) -> M:
        return self.model.objects.select_for_update().get(pk=pk)
