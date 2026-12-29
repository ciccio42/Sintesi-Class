# Ambiente del corso: ROS 2 Jazzy + Gazebo Harmonic + Nav2 + MoveIt 2
FROM osrf/ros:jazzy-desktop

# Pacchetti usati nelle lezioni 2-14
RUN apt-get update && apt-get install -y --no-install-recommends \
      python3-colcon-common-extensions \
      python3-numpy python3-matplotlib \
      nano less tree mesa-utils \
      ros-jazzy-demo-nodes-py \
      ros-jazzy-example-interfaces \
      ros-jazzy-joint-state-publisher-gui \
      ros-jazzy-xacro \
      ros-jazzy-teleop-twist-keyboard \
      ros-jazzy-ros-gz \
      ros-jazzy-robot-localization \
      ros-jazzy-slam-toolbox \
      ros-jazzy-navigation2 \
      ros-jazzy-nav2-bringup \
      ros-jazzy-moveit \
      ros-jazzy-moveit-resources-panda-moveit-config \
    && rm -rf /var/lib/apt/lists/*

# xdpyinfo, usato da verifica_ambiente.py
RUN apt-get update && apt-get install -y --no-install-recommends x11-utils \
    && rm -rf /var/lib/apt/lists/*

# Utente non root con lo stesso UID/GID dell'host: i file creati nel
# container restano modificabili anche fuori.
ARG UID=1000
ARG GID=1000
RUN userdel -r ubuntu 2>/dev/null || true; \
    groupadd -o -g ${GID} studente && \
    useradd -o -m -u ${UID} -g ${GID} -s /bin/bash studente && \
    echo "studente ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/studente

# Ogni terminale parte con ROS 2 e, se gia' compilato, con il workspace attivo
RUN printf '%s\n' \
      'source /opt/ros/jazzy/setup.bash' \
      'source /usr/share/colcon_argcomplete/hook/colcon-argcomplete.bash' \
      '[ -f ~/ros2_ws/install/setup.bash ] && source ~/ros2_ws/install/setup.bash' \
      >> /home/studente/.bashrc

USER studente
WORKDIR /home/studente/ros2_ws
CMD ["bash"]
