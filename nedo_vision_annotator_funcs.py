"""مولّد تلقائياً — مكتبة nedo_vision_annotator لـ APL.

مكتبة nedo_vision_annotator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nedo_vision_annotator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEDO_VISION_ANNOTATOR_FUNCS = {
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_انوتاتيون_إعداد": "nedo_vision_annotator.types.AutoAnnotationTypes.AnnotationConfig",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_انوتاتيون_يماج": "nedo_vision_annotator.types.AutoAnnotationTypes.AnnotationImage",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتات_كل_إعداد": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotateAllConfig",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتات_كل_ريكويست": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotateAllRequest",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتات_كل_ميساج": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotateAllMessage",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_نتيجة": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationResult",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_باوندينج_بوكس": "nedo_vision_annotator.types.AutoAnnotationTypes.BoundingBox",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_تيست_انوتاتيون_ريكويست": "nedo_vision_annotator.types.AutoAnnotationTypes.TestAnnotationRequest",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_تيست_اوتو_انوتاتيون_ميساج": "nedo_vision_annotator.types.AutoAnnotationTypes.TestAutoAnnotationMessage",
    "نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_ديتيكتيون_نتيجة": "nedo_vision_annotator.types.ZeroShotDetectionType.DetectionResult",
    "نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_ديتيكتيون_نتيجة_إلى_قاموس": "nedo_vision_annotator.types.ZeroShotDetectionType.DetectionResult.to_dict",
    "نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_ديتيكتيون_نتيجة_صفّي_حسب_سكور": "nedo_vision_annotator.types.ZeroShotDetectionType.DetectionResult.filter_by_score",
    "نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_ديفيك_نوع": "nedo_vision_annotator.types.ZeroShotDetectionType.DeviceType",
    "نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_موديل_إعداد": "nedo_vision_annotator.types.ZeroShotDetectionType.ModelConfig",
    "نيدو_فيسيون_انوتاتور_أنواع_زيرو_شوت_ديتيكتيون_نوع_موديل_إعداد_فاليدات": "nedo_vision_annotator.types.ZeroShotDetectionType.ModelConfig.validate",
    "نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير": "nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager",
    "نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_إيقاف": "nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.stop",
    "نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_بدء": "nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.start",
    "نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_جلب_بروسيسينج_إحصاءات": "nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.get_processing_stats",
    "نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_هل_بروسيسينج_ريدي": "nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.is_processing_ready",
    "نيدو_فيسيون_انوتاتور_انوتاتور_اوتو_انوتاتيون_ماناجير_اوتو_انوتاتيون_ماناجير_ينيتياليز": "nedo_vision_annotator.annotator.AutoAnnotationManager.AutoAnnotationManager.initialize",
    "نيدو_فيسيون_انوتاتور_انوتاتور_سيرفيك_انوتاتور_سيرفيك": "nedo_vision_annotator.annotator_service.AnnotatorService",
    "نيدو_فيسيون_انوتاتور_انوتاتور_سيرفيك_انوتاتور_سيرفيك_إيقاف": "nedo_vision_annotator.annotator_service.AnnotatorService.stop",
    "نيدو_فيسيون_انوتاتور_انوتاتور_سيرفيك_انوتاتور_سيرفيك_بدء": "nedo_vision_annotator.annotator_service.AnnotatorService.start",
    "نيدو_فيسيون_انوتاتور_انوتاتور_سيرفيك_انوتاتور_سيرفيك_ينيتياليز": "nedo_vision_annotator.annotator_service.AnnotatorService.initialize",
    "نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير": "nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler",
    "نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_إيقاف": "nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.stop",
    "نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_بدء": "nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.start",
    "نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_جلب_بروسيسور_إحصاءات": "nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.get_processor_stats",
    "نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_سيتوب": "nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.setup",
    "نيدو_فيسيون_انوتاتور_تاسكس_اوتو_انوتات_كل_هاندلير_اوتو_انوتات_كل_هاندلير_هل_كونيكتيد": "nedo_vision_annotator.tasks.AutoAnnotateAllHandler.AutoAnnotateAllHandler.is_connected",
    "نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير": "nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler",
    "نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_إيقاف": "nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.stop",
    "نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_بدء": "nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.start",
    "نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_جلب_بروسيسور_إحصاءات": "nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.get_processor_stats",
    "نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_سيتوب": "nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.setup",
    "نيدو_فيسيون_انوتاتور_تاسكس_تيست_اوتو_انوتاتيون_هاندلير_تيست_اوتو_انوتاتيون_هاندلير_هل_كونيكتيد": "nedo_vision_annotator.tasks.TestAutoAnnotationHandler.TestAutoAnnotationHandler.is_connected",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_باتش_إعداد": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.BatchConfig",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_بروسيسور_إعداد": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ProcessorConfig",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور_بروسيس_ديتيكتيونس": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor.process_detections",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور_بروسيس_ديتيكتيونس_اسينك": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor.process_detections_async",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور_كلينوب": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor.cleanup",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_بروسيسور_هل_ريدي": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionProcessor.is_ready",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_ريسبونس": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionResponse",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_ريكويست": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionRequest",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_موديل_فاكتوري": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionModelFactory",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_موديل_فاكتوري_إنشاء_موديل": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionModelFactory.create_model",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_ديتيكتيون_موديل_نوع": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.DetectionModelType",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_إنشاء_ديتيكتيون_ريكويست": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.create_detection_request",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_بروسيس_ديتيكتيونس": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.process_detections",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_بروسيس_ديتيكتيونس_اسينك": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.process_detections_async",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_جلب_إحصاءات": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.get_stats",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_كلينوب": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.cleanup",
    "نيدو_فيسيون_انوتاتور_تاسكس_زيروشوت_ديتيكتيون_بروسيسور_زيروشوت_ديتيكتيون_بروسيسور_هل_ريدي": "nedo_vision_annotator.tasks.ZeroshotDetectionProcessor.ZeroshotDetectionProcessor.is_ready",
    "نيدو_فيسيون_انوتاتور_داتاباس_أساس_أساس": "nedo_vision_annotator.database.base.Base",
    "نيدو_فيسيون_انوتاتور_داتاباس_سيسيون_داتاباس_سيسيون": "nedo_vision_annotator.database.session.DatabaseSession",
    "نيدو_فيسيون_انوتاتور_داتاباس_سيسيون_داتاباس_سيسيون_احذف_سيسيون": "nedo_vision_annotator.database.session.DatabaseSession.remove_session",
    "نيدو_فيسيون_انوتاتور_داتاباس_سيسيون_داتاباس_سيسيون_جلب_سيسيون": "nedo_vision_annotator.database.session.DatabaseSession.get_session",
    "نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_إعداد": "nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINOConfig",
    "نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_إعداد_فاليدات": "nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINOConfig.validate",
    "نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_ديتيكتيون": "nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINODetection",
    "نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_ديتيكتيون_انوتات_يماج": "nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINODetection.annotate_image",
    "نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_ديتيكتيون_بريديكت": "nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINODetection.predict",
    "نيدو_فيسيون_انوتاتور_زيروشوت_ديتيكتيون_جراوندينج_دينو_ديتيكتيون_جراوندينج_DINO_ديتيكتيون_حمّل_يماج": "nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection.GroundingDINODetection.load_image",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_أضف_انوتاتور_سيرفيك_سيرفيسير_إلى_سيرفير": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.add_AnnotatorServiceServicer_to_server",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_جلب_AI_موديل_قائمة": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.GetAIModelList",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_جلب_داتاسيت_قائمة": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.GetDatasetList",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_جلب_كونيكتيون_معلومات": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.GetConnectionInfo",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_جلب_يماج": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.GetImage",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_حدّث_ستاتوس": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.UpdateStatus",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_دونلود_AI_موديل": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.DownloadAIModel",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_ستوب": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceStub",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_جلب_AI_موديل_قائمة": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.GetAIModelList",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_جلب_داتاسيت_قائمة": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.GetDatasetList",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_جلب_كونيكتيون_معلومات": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.GetConnectionInfo",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_جلب_يماج": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.GetImage",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_حدّث_ستاتوس": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.UpdateStatus",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_دونلود_AI_موديل": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.DownloadAIModel",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيرفيسير_سيند_انوتاتيونس": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorServiceServicer.SendAnnotations",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_انوتاتور_سيرفيك_سيند_انوتاتيونس": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.AnnotatorService.SendAnnotations",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_أضف_اوتو_انوتاتيون_نتيجة_سيرفيك_سيرفيسير_إلى_سيرفير": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.add_AutoAnnotationResultServiceServicer_to_server",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultService",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_جلب_داتاسيت_عناصر": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultService.GetDatasetItems",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_ساف_انوتاتيون_نتيجة": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultService.SaveAnnotationResult",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_ستوب": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultServiceStub",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_سيرفيسير": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultServiceServicer",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_سيرفيسير_جلب_داتاسيت_عناصر": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultServiceServicer.GetDatasetItems",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_اوتو_انوتاتيون_نتيجة_سيرفيك_سيرفيسير_ساف_انوتاتيون_نتيجة": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.AutoAnnotationResultServiceServicer.SaveAnnotationResult",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_إيقاف": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.stop",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_بوبليش_ميساج": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.publish_message",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_بوبليش_ميساج_اسينك": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.publish_message_async",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_بيند_كويوي": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.bind_queue",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_ديسكونيكت": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.disconnect",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_ديكلار_كويوي": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.declare_queue",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_ديكلار_يكستشانج": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.declare_exchange",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_شغّل": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.run",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_كونيكت": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.connect",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_رابيت_MQ_بوبليشير_هل_كونيكتيد": "nedo_vision_annotator.services.RabbitMQPublisher.RabbitMQPublisher.is_connected",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_كويوي_إعداد": "nedo_vision_annotator.services.RabbitMQPublisher.QueueConfig",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_رابيت_MQ_بوبليشير_يكستشانج_إعداد": "nedo_vision_annotator.services.RabbitMQPublisher.ExchangeConfig",
    "نيدو_فيسيون_انوتاتور_كلي_مين": "nedo_vision_annotator.cli.main",
    "نيدو_فيسيون_انوتاتور_وتيل_هاردوار_ID_جلب_هاردوار_يد": "nedo_vision_annotator.util.HardwareID.get_hardware_id",
}

NEDO_VISION_ANNOTATOR_CONSTS = {
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_QUEUE_TEST_ريسبونس": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.QUEUE_TEST_RESPONSE",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_TEST_ريسبونس": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_TEST_RESPONSE",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_TEST_ريكويست": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_TEST_REQUEST",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_TYPE_ديريكت": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_TYPE_DIRECT",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_انوتات_ALL": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_ANNOTATE_ALL",
    "نيدو_فيسيون_انوتاتور_أنواع_اوتو_انوتاتيون_أنواع_اوتو_انوتاتيون_كونستانتس_يكستشانج_بروجريس": "nedo_vision_annotator.types.AutoAnnotationTypes.AutoAnnotationConstants.EXCHANGE_PROGRESS",
    "نيدو_فيسيون_انوتاتور_ديتيكتيون_رفديتر_افيلابل": "nedo_vision_annotator.detection.RFDETR_AVAILABLE",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_GRPC_جينيراتيد_فيرسيون": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.GRPC_GENERATED_VERSION",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_انوتاتور_سيرفيك_ب_2_جربك_GRPC_فيرسيون": "nedo_vision_annotator.services.AnnotatorService_pb2_grpc.GRPC_VERSION",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_GRPC_جينيراتيد_فيرسيون": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.GRPC_GENERATED_VERSION",
    "نيدو_فيسيون_انوتاتور_سيرفيسيس_اوتو_انوتاتيون_ب_2_جربك_GRPC_فيرسيون": "nedo_vision_annotator.services.AutoAnnotation_pb2_grpc.GRPC_VERSION",
}

IMPORT_MODULES = ['nedo_vision_annotator', 'nedo_vision_annotator.annotator.AnnotatorManager', 'nedo_vision_annotator.annotator.AutoAnnotationManager', 'nedo_vision_annotator.annotator_service', 'nedo_vision_annotator.cli', 'nedo_vision_annotator.config.ConfigurationManager', 'nedo_vision_annotator.core.DatasetManager', 'nedo_vision_annotator.core.ModelLoader', 'nedo_vision_annotator.database.base', 'nedo_vision_annotator.database.entities.DatasetAnnotation', 'nedo_vision_annotator.database.repositories.DatasetAnnotationRepository', 'nedo_vision_annotator.database.session', 'nedo_vision_annotator.detection', 'nedo_vision_annotator.detection.BaseDetector', 'nedo_vision_annotator.detection.RFDETRDetector', 'nedo_vision_annotator.detection.YOLODetector', 'nedo_vision_annotator.initializer.AppInitializer', 'nedo_vision_annotator.models.AIModel', 'nedo_vision_annotator.services.AnnotatorGrpcClient', 'nedo_vision_annotator.services.AnnotatorService_pb2_grpc', 'nedo_vision_annotator.services.AutoAnnotationGrpcClient', 'nedo_vision_annotator.services.AutoAnnotation_pb2_grpc', 'nedo_vision_annotator.services.GrpcClientBase', 'nedo_vision_annotator.services.RabbitMQConsumer', 'nedo_vision_annotator.services.RabbitMQPublisher', 'nedo_vision_annotator.tasks.AnnotationProcessor', 'nedo_vision_annotator.tasks.AnnotationSender', 'nedo_vision_annotator.tasks.AutoAnnotateAllHandler', 'nedo_vision_annotator.tasks.MessageHandler', 'nedo_vision_annotator.tasks.StatusReporter', 'nedo_vision_annotator.tasks.TestAutoAnnotationHandler', 'nedo_vision_annotator.tasks.ZeroshotDetectionProcessor', 'nedo_vision_annotator.types.AutoAnnotationTypes', 'nedo_vision_annotator.types.ZeroShotDetectionType', 'nedo_vision_annotator.util.HardwareID', 'nedo_vision_annotator.util.SystemMonitor', 'nedo_vision_annotator.zeroshot_detection.GroundingDinoDetection', 'nedo_vision_annotator.zeroshot_detection.ZeroShotDetection']
IMPORT_CHECK = r"(?<![\w.])(?:nedo_vision_annotator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEDO_VISION_ANNOTATOR_HELP = [
    "# nedo_vision_annotator - مكتبة nedo_vision_annotator للغة APL",
]

_NEDO_VISION_ANNOTATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nedo_vision_annotator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEDO_VISION_ANNOTATOR_CONSTS:
        return NEDO_VISION_ANNOTATOR_CONSTS[word]
    if word in NEDO_VISION_ANNOTATOR_FUNCS:
        return NEDO_VISION_ANNOTATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEDO_VISION_ANNOTATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEDO_VISION_ANNOTATOR_TOKEN.sub(_nedo_vision_annotator_replace, text)
