import importlib.util
from pathlib import Path


def load_assignment(directory, assignment):
    path = Path(directory).expanduser() / ASSIGNMENTS[assignment]["file"]
    if not path.is_file():
        raise FileNotFoundError(f"Dosya bulunamadı: {path}")
    spec = importlib.util.spec_from_file_location(f"rsg_participant_{assignment}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    function = ASSIGNMENTS[assignment]["function"]
    if not callable(getattr(module, function, None)):
        raise AttributeError(f"Gerekli fonksiyon bulunamadı: {function}()")
    return getattr(module, function)


ASSIGNMENTS = {
    "ters_kompliment": {"file": "1_ters_kompliment.py", "function": "ters_kompliment"},
    "mutasyon_tanimi": {"file": "2_mutasyon_tanimi.py", "function": "mutasyonlari_belirle"},
    "rna_translasyon": {"file": "3_rna_translasyon.py", "function": "rna_cevir"},
    "gc_orani": {"file": "4_gc_orani.py", "function": "gc_orani_hesapla"},
}
