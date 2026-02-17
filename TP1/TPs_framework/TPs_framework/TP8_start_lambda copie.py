import time
import subprocess
import threading


def run_command_in_docker(container_name, command):
    """
    Run a command for a container.

    :param container_name: Name of the Container
    :param command: Command that need to be processed for the container
    """
    try:
        docker_command = ["docker", "exec", container_name] + command
        print(f"Running command in container {container_name}: {' '.join(docker_command)}")
        subprocess.run(docker_command, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Command '{' '.join(command)}' failed with error: {e}")


def run_commands_in_parallel(commands):
    """
    Running all commands parallel, to start every process in parallel.

    :param commands: Commands with Container names
    """

    threads = []
    for container_name, command in commands:
        time.sleep(10)
        thread = threading.Thread(target=run_command_in_docker, args=(container_name, command))
        threads.append(thread)
        thread.start()
        print(f"{container_name} started command {command}")

    for thread in threads:
        thread.join()


def main():
    """
    Defining and running the commands.
    """

    commands = [
        ("producer", ["bash", "-c", "python3 generate-random-event_1_capteur.py"]),
        ("spark-master", ["bash", "-c",
                          "spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.4,com.datastax.spark:spark-cassandra-connector_2.12:3.5.0 --conf spark.cassandra.connection.host=cassandra1 --conf spark.cores.max=2 --conf spark.cassandra.connection.port=9042 --num-executors 1 --executor-cores 2 --total-executor-cores 2 TP7_speed_layer.py kafka-demo-events"]),
        ("spark-master", ["bash", "-c",
                          "spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.12:3.5.4 --conf spark.cores.max=2 --num-executors 1 --executor-cores 1 --total-executor-cores 2 TP7_speed_layer_save_parquet.py kafka-demo-events"])
    ]

    run_commands_in_parallel(commands)


if __name__ == "__main__":
    main()
