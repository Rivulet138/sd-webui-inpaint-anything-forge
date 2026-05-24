import os
import subprocess
import sys

required_packages = {
    "accelerate": "accelerate",
    "diffusers": "diffusers<0.32.0",
    "huggingface_hub": "huggingface-hub",
    "numpy": "numpy",
    "cv2": "opencv-python",
    "PIL": "Pillow",
    "segment_anything": "segment-anything",
    "transformers": "transformers",
    "ultralytics": "ultralytics",
    "tqdm": "tqdm",
    "packaging": "packaging",
    "loguru": "loguru",
    "rich": "rich",
    "pydantic": "pydantic",
    "timm": "timm",
    "onnxruntime": "onnxruntime",
    "hydra": "hydra-core",
    "iopath": "iopath",
}

forge_owned_packages = {
    "diffusers",
    "numpy",
    "PIL",
    "pydantic",
    "onnxruntime",
}

auto_install_forge_owned = os.environ.get(
    "INPAINT_ANYTHING_INSTALL_FORGE_OWNED_DEPS", ""
).lower() in {"1", "true", "yes"}


def install_package(install_name):
    try:
        import launch

        if getattr(getattr(launch, "args", None), "skip_install", False):
            print(f"Skipping {install_name}; WebUI was started with --skip-install.")
            return
        launch.run_pip(f"install {install_name}", f"Inpaint Anything requirement: {install_name}")
    except Exception:
        subprocess.run([sys.executable, "-m", "pip", "install", install_name], check=True)


for package, install_name in required_packages.items():
    try:
        __import__(package)
    except ImportError:
        if package in forge_owned_packages and not auto_install_forge_owned:
            print(
                f"Skipping automatic install of Forge Neo-owned dependency {install_name}. "
                "Install a Forge-compatible version manually, or set "
                "INPAINT_ANYTHING_INSTALL_FORGE_OWNED_DEPS=1 to opt in."
            )
            continue
        try:
            install_package(install_name)
            print(f"Successfully installed {install_name}.")
        except subprocess.CalledProcessError:
            print(f"Can't install {install_name}. Please follow the readme to install manually.")
