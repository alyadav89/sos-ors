class BaseCRUDService:
    model = None

    @classmethod
    def get_all(cls):
        return cls.model.objects.all()

    @classmethod
    def get_active(cls):
        return cls.model.objects.filter(is_active=True)

    @classmethod
    def get_by_id(cls, pk):
        return cls.model.objects.get(pk=pk)

    @classmethod
    def create(cls, **data):
        return cls.model.objects.create(**data)

    @classmethod
    def update(cls, instance, **data):
        for key, value in data.items():
            setattr(instance, key, value)

        instance.save()
        return instance

    @classmethod
    def delete(cls, instance):
        instance.delete()

    @classmethod
    def soft_delete(cls, instance):
        instance.is_active = False
        instance.save(update_fields=["is_active", "updated_at"])
        return instance