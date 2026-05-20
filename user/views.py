import json
import mimetypes
import os
import random
from wsgiref.util import FileWrapper

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, StreamingHttpResponse
from django.shortcuts import redirect, render

from .forms import GiperParametrs, ImageForm, NeironForm
from .ml import (
    DEFAULT_MODEL_FILENAME,
    build_model,
    format_history,
    load_fashion_mnist,
    load_model_from_path,
    parse_train_params_from_form,
    plot_model_diagram,
    predict_image,
    save_model,
    train_model,
)
from .models import UserImage, UserNeiron


@login_required
def userview(request):
    if request.method == "GET":
        imageForm = ImageForm()
        neironForm = NeironForm()
    else:
        imageForm = ImageForm(request.POST, request.FILES)
        redirects = False
        if request.method == "POST" and imageForm.is_valid():
            try:
                obj = UserImage.objects.get(profile_user=request.user)
                obj.razpoz_img = request.FILES["razpoz_img"]
            except UserImage.DoesNotExist:
                obj = imageForm.save(commit=False)
                obj.profile_user = request.user
            obj.objectveroit = None
            obj.objectimg = None
            obj.save()
            redirects = True
        neironForm = NeironForm(request.POST, request.FILES)
        if request.method == "POST" and neironForm.is_valid():
            try:
                obj = UserNeiron.objects.get(profile_user=request.user)
                obj.neiron_file = request.FILES["neiron_file"]
            except UserNeiron.DoesNotExist:
                obj = neironForm.save(commit=False)
                obj.profile_user = request.user
            obj.save()
            redirects = True
        if redirects:
            return redirect("/")
    try:
        images = UserImage.objects.get(profile_user=request.user)
    except UserImage.DoesNotExist:
        images = None
    try:
        files = UserNeiron.objects.get(profile_user=request.user)
    except UserNeiron.DoesNotExist:
        files = None
    return render(
        request,
        "userview.html",
        {
            "imageForm": imageForm,
            "neironForm": neironForm,
            "files": files,
            "images": images,
        },
    )


@login_required
def startRaspoz(request):
    filepath = UserNeiron.objects.get(profile_user=request.user)
    imgP = UserImage.objects.get(profile_user=request.user)
    try:
        model = load_model_from_path(filepath.neiron_file.path)
    except Exception as e:
        print(e)
        filepath.neiron_file = "failed"
        filepath.save()
        imgP.objectimg = None
        imgP.objectveroit = None
        imgP.save()
        return redirect("/")

    try:
        _, veroit, name = predict_image(model, imgP.razpoz_img.path)
    except Exception as e:
        print(e)
        filepath.neiron_file = "failed"
        filepath.save()
        imgP.objectimg = None
        imgP.objectveroit = None
        imgP.save()
        return redirect("/")

    imgP.objectimg = name
    imgP.objectveroit = veroit
    imgP.save()
    return redirect("/")


@login_required
def downloadFile(request):
    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        from .drive_client import download_images_from_drive

        download_images_from_drive(settings.BASE_DIR)
        return JsonResponse({"s": True})
    return JsonResponse({"error": "errr"})


@login_required
def configuration(request):
    giperparametrs_form = GiperParametrs()

    if request.headers.get("x-requested-with") == "XMLHttpRequest":
        giperparametrs_form = GiperParametrs(request.POST)
        if giperparametrs_form.is_valid():
            params = parse_train_params_from_form(
                giperparametrs_form.cleaned_data, giperparametrs_form.data
            )
            x_train, y_train, x_test, y_test = load_fashion_mnist()
            model = build_model(params)
            history = train_model(model, x_train, y_train, params)
            scores = model.evaluate(x_test, y_test, verbose=0)
            metrics = format_history(history)

            plot_model_name = (
                "media/images/model_plot_" + str(random.randint(1, 9999999)) + ".png"
            )
            plot_path = plot_model_diagram(model, plot_model_name)

            model_path = os.path.join(settings.BASE_DIR, DEFAULT_MODEL_FILENAME)
            save_model(model, model_path)

            return JsonResponse(
                {
                    "s": True,
                    "result": round(scores[1] * 100, 4),
                    "firstDataSet": json.dumps(metrics["accuracy"]),
                    "secondDataSet": json.dumps(metrics["val_accuracy"]),
                    "lostDataEd": json.dumps(metrics["loss"]),
                    "lostDataPr": json.dumps(metrics["val_loss"]),
                    "plot_model": plot_path or "",
                }
            )
        return JsonResponse({"error": giperparametrs_form.errors})
    return render(
        request, "configuration.html", {"Giperparametrs": giperparametrs_form}
    )


@login_required
def download_file(request):
    the_file = os.path.join(settings.BASE_DIR, DEFAULT_MODEL_FILENAME)
    filename = os.path.basename(the_file)
    chunk_size = 8192
    response = StreamingHttpResponse(
        FileWrapper(open(the_file, "rb"), chunk_size),
        content_type=mimetypes.guess_type(the_file)[0],
    )
    response["Content-Length"] = os.path.getsize(the_file)
    response["Content-Disposition"] = f"attachment; filename={filename}"
    return response
