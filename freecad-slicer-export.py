import FreeCAD, FreeCADGui, Mesh, subprocess, os, tempfile, shutil, threading

def run_slicer(filepath, temp_dir):
    slicer = shutil.which("prusa-slicer")
    if slicer:
        subprocess.run([slicer, filepath])
    try:
        shutil.rmtree(temp_dir)
    except OSError:
        pass

selection = FreeCADGui.Selection.getSelection()
if selection:
    temp_dir = tempfile.mkdtemp()
    obj = selection[0]
    filename = obj.Label.replace(" ", "_") + ".stl"
    path = os.path.join(temp_dir, filename)

    Mesh.export(selection, path)

    threading.Thread(target=run_slicer, args=(path, temp_dir), daemon=True).start()