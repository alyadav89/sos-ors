from django.contrib import messages
from django.contrib.messages.views import SuccessMessageMixin
from django.shortcuts import redirect
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from common.pagination import PaginationMixin
from common.views.mixins import BaseLoginRequiredMixin


class BaseListView(BaseLoginRequiredMixin, PaginationMixin, ListView):
    ordering = ["-id"]

    def get_queryset(self):
        queryset = super().get_queryset()

        if hasattr(self.model, "is_active"):
            queryset = queryset.filter(is_active=True)

        return queryset


class BaseCreateView(BaseLoginRequiredMixin, SuccessMessageMixin, CreateView):
    success_message = "Record created successfully."

    def form_valid(self, form):
        messages.success(self.request, self.success_message)
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Please correct the errors below.")
        return super().form_invalid(form)


class BaseUpdateView(BaseLoginRequiredMixin, SuccessMessageMixin, UpdateView):
    success_message = "Record updated successfully."

    def form_valid(self, form):
        messages.success(self.request, self.success_message)
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, "Please correct the errors below.")
        return super().form_invalid(form)


class BaseDeleteView(BaseLoginRequiredMixin, DeleteView):
    success_message = "Record deleted successfully."
    soft_delete = True

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        if self.soft_delete and hasattr(self.object, "is_active"):
            self.object.is_active = False
            self.object.save(update_fields=["is_active", "updated_at"])
        else:
            self.object.delete()

        messages.success(self.request, self.success_message)
        return redirect(self.get_success_url())