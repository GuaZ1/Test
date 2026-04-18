import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, 'data')
DATASET_DIR = os.path.join(DATA_DIR, 'dataset')
MODELS_DIR = os.path.join(DATA_DIR, 'models')

MATURITY_CLASSES = ['unripe', 'semi_ripe', 'ripe', 'overripe']
MATURITY_LABELS = {
    'unripe': '未成熟',
    'semi_ripe': '半成熟',
    'ripe': '成熟',
    'overripe': '过熟'
}

GRADE_CLASSES = ['grade_1', 'grade_2', 'grade_3']
GRADE_LABELS = {
    'grade_1': '一级',
    'grade_2': '二级',
    'grade_3': '三级'
}

IMG_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 20

for dir_path in [DATA_DIR, DATASET_DIR, MODELS_DIR]:
    os.makedirs(dir_path, exist_ok=True)
