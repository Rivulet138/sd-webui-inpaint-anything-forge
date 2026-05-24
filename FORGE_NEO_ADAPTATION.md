# Forge Neo Adaptation

This fork adapts sd-webui-inpaint-anything-forge for sd-webui-forge-neo.

## Scope

- Adds a local `imghdr` compatibility module for Python 3.13.
- Updates threading/server handling for Forge Neo startup behavior.
- Keeps optional runtime behavior guarded instead of failing during extension import.
- Stops automatic startup installation of Forge Neo-owned dependencies such as `diffusers`, `numpy`, `Pillow`, `pydantic`, and `onnxruntime`. Set `INPAINT_ANYTHING_INSTALL_FORGE_OWNED_DEPS=1` only when intentionally opting in.

## Validation

- Modified Python files compile under the Forge Neo Python environment.
