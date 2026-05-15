from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage

from image_enhancement.fuzzy import enhance_image
from feature_extraction.extract import extract_features
from feature_fusion.fuse import fuse_features
from classification.predict import classify

import os
from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage

from image_enhancement.fuzzy import enhance_image
from feature_extraction.extract import extract_features
from feature_fusion.fuse import fuse_features
from classification.predict import classify


def upload_image(request):
    if request.method == 'POST' and request.FILES.get('ct_image'):
        image = request.FILES['ct_image']

        fs = FileSystemStorage(location='media/ct_images/')
        filename = fs.save(image.name, image)

        # ✅ CORRECT PATH JOIN
        image_path = os.path.join('media', 'ct_images', filename)

        request.session['image_path'] = image_path

        return redirect('result')

    return render(request, 'upload.html')



def result_view(request):
    image_path = request.session.get('image_path')

    if not image_path:
        return redirect('upload')

    # 1️⃣ Image Enhancement
    enhanced_path = enhance_image(image_path)

    # 2️⃣ Feature Extraction
    f1, f2 = extract_features(enhanced_path)

    # 3️⃣ Feature Fusion
    fused_features = fuse_features(f1, f2)

    # 4️⃣ Classification
    result, confidence = classify(fused_features)

    image_url = '/' + image_path.replace(os.sep, '/')

    context = {
        'result': result,
        'confidence': confidence,
        'image_url': image_url,
    }

    return render(request, 'result.html', context)
