
# Import PyTorch to check the installed version and GPU availability
import torch

# Display the Installed PyTorch Version and CUDA Availability
# Check whether the installed PyTorch version can access CUDA
print("PyTorch Version:", torch.__version__)
print("CUDA Available:", torch.cuda.is_available())

# Verify GPU Configuration
# Display GPU details when CUDA is available
if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
    print("CUDA Version:", torch.version.cuda)
else:
    # Display a warning when no compatible GPU is detected
    print("GPU not available. Please check your PyTorch installation.")
