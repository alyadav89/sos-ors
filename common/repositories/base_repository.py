class BaseRepository:
    model = None

    @classmethod
    def all(cls):
        return cls.model.objects.all()

    @classmethod
    def active(cls):
        return cls.model.objects.filter(is_active=True)

    @classmethod
    def get_by_id(cls, pk):
        return cls.model.objects.get(pk=pk)

    @classmethod
    def filter(cls, **conditions):
        return cls.model.objects.filter(**conditions)

    @classmethod
    def exists(cls, **conditions):
        return cls.model.objects.filter(**conditions).exists()

    @classmethod
    def create(cls, **data):
        return cls.model.objects.create(**data)