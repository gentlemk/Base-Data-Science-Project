from pathlib import Path
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent

def save_plot(filename: str, folder: str = '', dpi: int = 300, tight: bool = True):
    '''
    Сохраняет текущий график mathplotlib в папку.
    
    Параметры:
    filename (str) - имя файла.
    folder (str) - Папка для сохранения. По умолчанию сохраняет напрямую в 'reports/figures'.
    dpi (int) - Качество изображения, по умолчанию 300.
    tight (bool) - Обрезать ли лишние белые поля вокруг графика. По умолчанию True.  
    '''
    
    folder_path = BASE_DIR / 'reports' / 'figures'
    
    if folder:
        folder_path = folder_path / folder
        
    folder_path.mkdir(parents=True, exist_ok=True)
    
    file_path = folder_path / filename
    
    if tight:
        plt.savefig(file_path, dpi=dpi, bbox_inches='tight')
    else:
        plt.savefig(file_path, dpi=dpi)
        
    print(f'График сохранен: {file_path}')
    
    
    
    
    