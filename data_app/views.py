from django.shortcuts import render
from .models import DataEntry
from .forms import DataEntryForm


def home(request):
    message = ""
    status = ""

    if request.method == "POST":
        form = DataEntryForm(request.POST)

        if form.is_valid():
            content = form.cleaned_data["content"].strip()

            if not content:
                message = "Invalid data! Please enter valid information."
                status = "Invalid"

            elif DataEntry.objects.filter(
                content__iexact=content
            ).exists():

                message = "Duplicate data detected! Data was not saved."
                status = "Duplicate"

            else:
                DataEntry.objects.create(
                    content=content,
                    status="Unique"
                )

                message = "Unique data verified and saved successfully!"
                status = "Unique"

    else:
        form = DataEntryForm()

    entries = DataEntry.objects.all().order_by("-created_at")

    context = {
        "form": form,
        "message": message,
        "status": status,
        "entries": entries,
    }

    return render(request, "data_app/home.html", context)