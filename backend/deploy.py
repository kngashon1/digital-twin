import os
import shutil
import zipfile
import subprocess


def main():
    print("Creating Lambda deployment package...")

    # Clean up
    if os.path.exists("lambda-package"):
        shutil.rmtree("lambda-package")
    if os.path.exists("lambda-deployment.zip"):
        os.remove("lambda-deployment.zip")

    # Create package directory
    os.makedirs("lambda-package")

    # Install dependencies using Docker with Lambda runtime image
    print("Installing dependencies for Lambda runtime...")

    subprocess.run(
        [
            "docker", "run", "--rm",
            "-v", f"{os.getcwd()}:/var/task",
            "--platform", "linux/amd64",
            "--entrypoint", "",
            "public.ecr.aws/lambda/python:3.12",
            "/bin/sh", "-c",
            "pip install -r /var/task/requirements.txt -t /var/task/lambda-package"
        ],
        check=True,
    )

    # Copy application files (ALL required .py files)
    print("Copying application files...")
    python_files = [
        "server.py",
        "lambda_handler.py",
        "context.py",
        "resources.py",
        "six.py"
    ]

    for file in python_files:
        if os.path.exists(file):
            shutil.copy2(file, "lambda-package/")
        else:
            print(f"WARNING: {file} not found!")

    # Copy data directory
    if os.path.exists("data"):
        shutil.copytree("data", "lambda-package/data")
    else:
        print("WARNING: data/ directory not found!")

    # Create zip
    print("Creating zip file...")
    with zipfile.ZipFile("lambda-deployment.zip", "w", zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk("lambda-package"):
            for file in files:
                file_path = os.path.join(root, file)
                arcname = os.path.relpath(file_path, "lambda-package")
                zipf.write(file_path, arcname)

    size_mb = os.path.getsize("lambda-deployment.zip") / (1024 * 1024)
    print(f"✓ Created lambda-deployment.zip ({size_mb:.2f} MB)")


if __name__ == "__main__":
    main()
