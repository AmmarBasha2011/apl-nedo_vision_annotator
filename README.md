Last updated: 2026-12-08

# مكتبة nedo_vision_annotator للغة APL

مكتبة nedo_vision_annotator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `nedo_vision_annotator`.

## التثبيت

```
عمار مكتبة تحميل nedo_vision_annotator
```

أو من داخل مشروعك:

```apl
استورد nedo_vision_annotator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `nedo_vision_annotator`، فلازم تكون متسطبة:

```
pip install nedo-vision-annotator
```

## الكلمات اللي بتضيفها

**119 عنصراً عربياً** (الدوال: 108، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_انوتاتيون_إعداد` | `nedo_vision_annotator.types.AutoAnnotationTypes.AnnotationConfig` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_انوتاتيون_يماج` | `nedo_vision_annotator.types.AutoAnnotationTypes.AnnotationImage` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتات_كل_إعداد` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotateAllConfig` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتات_كل_ريكويست` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotateAllRequest` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتات_كل_ميساج` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotateAllMessage` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_نتيجة` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationResult` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_باوندينج_بوكس` | `nedo_vision_annotator.types.AutoAnnotationTypes.BoundingBox` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_تيست_انوتاتيون_ريكويست` | `nedo_vision_annotator.types.AutoAnnotationTypes.TestAnnotationRequest` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_تيست_اوتو_انوتاتيون_ميساج` | `nedo_vision_annotator.types.AutoAnnotationTypes.TestAutoAnnotationMessage` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_ديتيكتيون_نتيجة` | `nedo_vision_annotator.types.ZeroShotDetectionType.DetectionResult` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_ديتيكتيون_نتيجة_إلى_قاموس` | `nedo_vision_annotator.types.ZeroShotDetectionType.DetectionResult.to_dict` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_ديتيكتيون_نتيجة_صفّي_حسب_سكور` | `nedo_vision_annotator.types.ZeroShotDetectionType.DetectionResult.filter_by_score` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_ديفيك_نوع` | `nedo_vision_annotator.types.ZeroShotDetectionType.DeviceType` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_موديل_إعداد` | `nedo_vision_annotator.types.ZeroShotDetectionType.ModelConfig` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_موديل_إعداد_فاليدات` | `nedo_vision_annotator.types.ZeroShotDetectionType.ModelConfig.validate` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير` | `nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_إيقاف` | `nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.stop` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_بدء` | `nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.start` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_جلب_بروسيسينج_إحصاءات` | `nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.get_processing_stats` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_هل_بروسيسينج_ريدي` | `nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.is_processing_ready` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_ينيتياليز` | `nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.initialize` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_سيرفيك_انوتاتور_سيرفيك` | `nedo_vision_annotator.annotator_service.AnnotatorService` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_سيرفيك_انوتاتور_سيرفيك_إيقاف` | `nedo_vision_annotator.annotator_service.AnnotatorService.stop` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_سيرفيك_انوتاتور_سيرفيك_بدء` | `nedo_vision_annotator.annotator_service.AnnotatorService.start` | دالة |
| `نيدو_فيسيون_انوتاتور_انوتاتور_سيرفيك_انوتاتور_سيرفيك_ينيتياليز` | `nedo_vision_annotator.annotator_service.AnnotatorService.initialize` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير` | `nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_إيقاف` | `nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.stop` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_بدء` | `nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.start` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_جلب_بروسيسور_إحصاءات` | `nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.get_processor_stats` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_سيتوب` | `nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.setup` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_هل_كونيكتيد` | `nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.is_connected` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير` | `nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_إيقاف` | `nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.stop` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_بدء` | `nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.start` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_جلب_بروسيسور_إحصاءات` | `nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.get_processor_stats` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_سيتوب` | `nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.setup` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_هل_كونيكتيد` | `nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.is_connected` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_باتش_إعداد` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.BatchConfig` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_بروسيسور_إعداد` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ProcessorConfig` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور_بروسيس_ديتيكتيونس` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor.process_detections` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور_بروسيس_ديتيكتيونس_اسينك` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor.process_detections_async` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور_كلينوب` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor.cleanup` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور_هل_ريدي` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor.is_ready` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_ريسبونس` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionResponse` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_ريكويست` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionRequest` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_موديل_فاكتوري` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionModelFactory` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_موديل_فاكتوري_إنشاء_موديل` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionModelFactory.create_model` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_موديل_نوع` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionModelType` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_إنشاء_ديتيكتيون_ريكويست` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.create_detection_request` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_بروسيس_ديتيكتيونس` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.process_detections` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_بروسيس_ديتيكتيونس_اسينك` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.process_detections_async` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_جلب_إحصاءات` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.get_stats` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_كلينوب` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.cleanup` | دالة |
| `نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_هل_ريدي` | `nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.is_ready` | دالة |
| `نيدو_فيسيون_انوتاتور_داتاباس_أساس_أساس` | `nedo_vision_annotator.database.base.Base` | دالة |
| `نيدو_فيسيون_انوتاتور_داتاباس_سيسيون_داتاباس_سيسيون` | `nedo_vision_annotator.database.session.DatabaseSession` | دالة |
| `نيدو_فيسيون_انوتاتور_داتاباس_سيسيون_داتاباس_سيسيون_احذف_سيسيون` | `nedo_vision_annotator.database.session.DatabaseSession.remove_session` | دالة |
| `نيدو_فيسيون_انوتاتور_داتاباس_سيسيون_داتاباس_سيسيون_جلب_سيسيون` | `nedo_vision_annotator.database.session.DatabaseSession.get_session` | دالة |
| `نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_إعداد` | `nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINOConfig` | دالة |
| `نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_إعداد_فاليدات` | `nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINOConfig.validate` | دالة |
| `نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_ديتيكتيون` | `nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINODetection` | دالة |
| `نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_ديتيكتيون_انوتات_يماج` | `nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINODetection.annotate_image` | دالة |
| `نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_ديتيكتيون_بريديكت` | `nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINODetection.predict` | دالة |
| `نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_ديتيكتيون_حمّل_يماج` | `nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINODetection.load_image` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_أضف_انوتاتور_سيرفيك_سيرفيسير_إلى_سيرفير` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.add_AnnotatorServiceServicer_to_server` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_جلب_AI_موديل_قائمة` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.GetAIModelList` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_جلب_داتاسيت_قائمة` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.GetDatasetList` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_جلب_كونيكتيون_معلومات` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.GetConnectionInfo` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_جلب_يماج` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.GetImage` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_حدّث_ستاتوس` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.UpdateStatus` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_دونلود_AI_موديل` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.DownloadAIModel` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_ستوب` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceStub` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_جلب_AI_موديل_قائمة` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.GetAIModelList` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_جلب_داتاسيت_قائمة` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.GetDatasetList` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_جلب_كونيكتيون_معلومات` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.GetConnectionInfo` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_جلب_يماج` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.GetImage` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_حدّث_ستاتوس` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.UpdateStatus` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_دونلود_AI_موديل` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.DownloadAIModel` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_سيند_انوتاتيونس` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.SendAnnotations` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيند_انوتاتيونس` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.SendAnnotations` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_أضف_اوتو_انوتاتيون_نتيجة_سيرفيك_سيرفيسير_إلى_سيرفير` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.add_AutoAnnotationResultServiceServicer_to_server` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultService` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_جلب_داتاسيت_عناصر` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultService.GetDatasetItems` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_ساف_انوتاتيون_نتيجة` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultService.SaveAnnotationResult` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_ستوب` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultServiceStub` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_سيرفيسير` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultServiceServicer` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_سيرفيسير_جلب_داتاسيت_عناصر` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultServiceServicer.GetDatasetItems` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_سيرفيسير_ساف_انوتاتيون_نتيجة` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultServiceServicer.SaveAnnotationResult` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_إيقاف` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.stop` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_بوبليش_ميساج` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.publish_message` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_بوبليش_ميساج_اسينك` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.publish_message_async` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_بيند_كويوي` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.bind_queue` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_ديسكونيكت` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.disconnect` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_ديكلار_كويوي` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.declare_queue` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_ديكلار_يكستشانج` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.declare_exchange` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_شغّل` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.run` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_كونيكت` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.connect` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_هل_كونيكتيد` | `nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.is_connected` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_كويوي_إعداد` | `nedo_vision_annotator.services.RabbitMQPublisher.QueueConfig` | دالة |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_يكستشانج_إعداد` | `nedo_vision_annotator.services.RabbitMQPublisher.ExchangeConfig` | دالة |
| `نيدو_فيسيون_انوتاتور_كلي_مين` | `nedo_vision_annotator.cli.main` | دالة |
| `نيدو_فيسيون_انوتاتور_وتيل_هاردوار_ID_جلب_هاردوار_يد` | `nedo_vision_annotator.util.HardwareID.get_hardware_id` | دالة |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_QUEUE_TEST_ريسبونس` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.QUEUE_TEST_RESPONSE` | ثابت |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_TEST_ريسبونس` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_TEST_RESPONSE` | ثابت |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_TEST_ريكويست` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_TEST_REQUEST` | ثابت |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_TYPE_ديريكت` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_TYPE_DIRECT` | ثابت |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_انوتات_ALL` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_ANNOTATE_ALL` | ثابت |
| `نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_بروجريس` | `nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_PROGRESS` | ثابت |
| `نيدو_فيسيون_انوتاتور_ديتيكتيون_رفديتر_افيلابل` | `nedo_vision_annotator.detection.RFDETR_AVAILABLE` | ثابت |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_GRPC_جينيراتيد_فيرسيون` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.GRPC_GENERATED_VERSION` | ثابت |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_GRPC_فيرسيون` | `nedo_vision_annotator.services.AnnotatorService_pb2_grpc.GRPC_VERSION` | ثابت |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_GRPC_جينيراتيد_فيرسيون` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.GRPC_GENERATED_VERSION` | ثابت |
| `نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_GRPC_فيرسيون` | `nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.GRPC_VERSION` | ثابت |
