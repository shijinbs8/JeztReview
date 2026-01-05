from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from .models import Design, DesignLike, DesignFeedback


def get_client_ip(request):
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        return x_forwarded_for.split(',')[0]
    return request.META.get('REMOTE_ADDR')



def design_list(request):
    designs = Design.objects.all().order_by('-created_at')
    return render(request, 'design_list.html', {'designs': designs})


def design_detail(request, pk):
    design = get_object_or_404(Design, pk=pk)
    ip = get_client_ip(request)

    if request.method == 'POST':

        if 'like' in request.POST:
            DesignLike.objects.get_or_create(
                design=design,
                ip_address=ip
            )

        if 'comment' in request.POST:
            comment = request.POST.get('comment')
            name = request.POST.get('name', '')
            if comment:
                DesignFeedback.objects.create(
                    design=design,
                    name=name,
                    comment=comment
                )

        return redirect('design_detail', pk=pk)

    already_liked = DesignLike.objects.filter(
        design=design,
        ip_address=ip
    ).exists()

    return render(
        request,
        'design_detail.html',
        {
            'design': design,
            'already_liked': already_liked
        }
    )

import base64
from django.core.files.base import ContentFile
from django.shortcuts import render, redirect
from django.contrib.admin.views.decorators import staff_member_required

from .models import Design
@staff_member_required
def add_design(request):
    print("➡️ add_design view called")

    if request.method == 'POST':
        print("📥 POST request received")

        title = request.POST.get('title')
        description = request.POST.get('description', '')
        link = request.POST.get('link', '')

        img1_data = request.POST.get('image_1_cropped')
        img2_data = request.POST.get('image_2_cropped')

        print("📝 Title:", title)
        print("🖼 Image 1 cropped exists:", bool(img1_data))
        print("🖼 Image 2 cropped exists:", bool(img2_data))

        def base64_to_file(data, filename):
            format, imgstr = data.split(';base64,')
            ext = format.split('/')[-1]
            return ContentFile(
                base64.b64decode(imgstr),
                name=f"{filename}.{ext}"
            )

        if title and img1_data and img2_data:
            print("✅ Decoding cropped images")

            image_1 = base64_to_file(img1_data, 'design_1')
            image_2 = base64_to_file(img2_data, 'design_2')

            design = Design.objects.create(
                title=title,
                description=description,
                link=link,
                image_1=image_1,
                image_2=image_2
            )

            print("🎉 Design saved successfully:", design.id)
            return redirect('design_list')

        else:
            print("⚠️ Validation failed")

    return render(request, 'add_design.html')
