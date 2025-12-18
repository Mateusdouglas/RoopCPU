# 🧵 Roop Setup & Usage Guide

Welcome to the Roop Wiki! This guide will walk you through the **installation**, **setup**, and **usage** of Roop — from start to creating a **face-swapped video**.

---

## 📦 Installation

> **Disclaimer:**
> This repository is only intended for use on **Windows** (with Nvidia CUDA).
> If you're using Linux, please refer to:
> [GitHub - Mateusdouglas/Roop-experimental](https://github.com/aquawaves/Roop-experimental): GUI-focused roop with Linux support.

---

### 🗂️ Folder Setup

Select a folder, or create one (not `/system32`).
Once you're in that folder, you can right-click it and select **"Open in Terminal"**.

---

### 📥 Clone the Repository

```bash
git clone https://github.com/Mateusdouglas/Roop
run install.bat
cd Roop
python Roop.py
```

or,

Download the `.zip` from GitHub and unzip to your folder.

---

### 🐍 Set Up a Local Virtual Environment

Inside CMD, make sure you are in the Roop folder. You should have `/roop`, `/models`, as subfolders.

```bash
# create the virtual environment
python.exe -m venv venv

# activate the local venv
.\venv\Scripts\activate

# check if you have installed the correct python version (Python 3.10.X)
python --version

# install the dependencies for Roop
.\venv\Scripts\pip.exe install -r .\requirements.txt
```

#### Or using Anaconda:

```bash
# create a conda venv with the correct python version
conda create -n Roop python=3.10.13

# activate the virtual environment
conda activate Roop

# install the dependencies
python -m pip install -r requirements.txt
```

> **Important:**
> Make sure that you install the virtual environment with the **correct python version**.
> Roop only works with **any 3.10 version**, nothing older or newer than that.

---

## 📁 Download and Install 3rd-party Dependencies

---

### 🔻 Install the Models

To get access to all the features of Roop, you need to download the models from [here](https://drive.google.com/drive/folders/1Uok2KgfGPf42FlM43H7JVkHF1jcLFurP?usp=drive_link).
You need **all of the files**.

📂 **Place the downloaded model files in the** `Roop/models` **folder**

---

### ⚙️ External Dependencies

#### 🔹 FFMPEG

* Download FFMPEG [here](https://ffmpeg.org/download.html)

---

#### 🔹 CUDA Toolkit 11.8 (needed if utilizing GPU)

* Follow these instructions to install [CUDA Toolkit v11.8](https://developer.nvidia.com/cuda-11-8-0-download-archive)

* **Check if the installation was successful** (run in terminal):

```bash
nvcc --version
```

---

#### 🔹 cuDNN ≥ v8.5 for CUDA 11.x (needed if utilizing GPU)

* Download cuDNN ≥ v8.5 from [NVIDIA cuDNN page](https://developer.nvidia.com/cudnn)

* Follow these instructions to install cuDNN

---

## 🔄 How to Update

To update the repository to its latest version, simply navigate to the Roop directory and open the terminal.

```bash
# pull and apply the latest updates from Github
git fetch --all

# Reset the repository to its latest version
# local files like the venv remain untouched
git reset --hard origin/master
```

---

## 🎬 How to Use Roop

---

### 📁 Choose Your Files

* Choose your **target video**, **source**, and **output** directories

---

### 🧠 Start Roop Backend

* Start the Roop backend by clicking on the button **Start Roop**

---

### 📹 Select the Input Video

* Swap the face in the live preview

* Scroll to a frame with the face you want to swap

* Click **Find Faces** to scan contained faces

* Select the desired face that was found

* Select an **Input Face** to assign to the **Found Face** that is highlighted

* **Shift-click** multiple Input Faces to use a blended version

* Click **Swap Faces** to see the changes in the video preview

---

### 🎨 (Optional) Apply Filters

* Apply filters like the **Restorer model** to modify and improve the results

---

### 💾 Export the Video to Disk

1. Go to the **starting frame** of your video
2. Press **Record** to arm the Play button for recording
3. Press the **Play** button to start the recording
4. Press **Play** again to stop the recording, or wait for the video to reach the end

---

> **Disclaimer:**
> Modules like the **GFPGAN**, **CLIP**, **Occluder**, and **Mouth Parser** are not automatically loaded into memory until you activate them manually.
> This saves you precious memory and allows you to increase the amount of threads if you have lower memory.

---

✅ You’re all set! Follow these steps and you’ll be ready to swap faces using **Roop**.