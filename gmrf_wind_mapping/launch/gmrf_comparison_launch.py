from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


GMRF_PARAMS = {
    "map_yaml_file": "/app/csv_wind_data/10x6_central_obstacle/occupancy.yaml",
    "cell_size": 0.25,
    "observation_var_wind_speed": 0.00025,
    "observation_var_wind_direction": 0.00025,
    "GMRF_lambdaPrior_advection": 10.0,
    "GMRF_lambdaPrior_mass_conservation": 100.0,
    "GMRF_lambdaPrior_diffusion": 0.0001,
    "GMRF_lambdaPrior_obstacles": 100.0,
    "num_iterations_MAP": 25,
}


def generate_launch_description():
    map_yaml_file = LaunchConfiguration("map_yaml_file")
    cell_size = ParameterValue(LaunchConfiguration("cell_size"), value_type=float)
    lambda_advection = ParameterValue(
        LaunchConfiguration("GMRF_lambdaPrior_advection"),
        value_type=float,
    )
    lambda_mass_conservation = ParameterValue(
        LaunchConfiguration("GMRF_lambdaPrior_mass_conservation"),
        value_type=float,
    )
    lambda_diffusion = ParameterValue(
        LaunchConfiguration("GMRF_lambdaPrior_diffusion"),
        value_type=float,
    )
    lambda_obstacles = ParameterValue(
        LaunchConfiguration("GMRF_lambdaPrior_obstacles"),
        value_type=float,
    )
    num_iterations_map = ParameterValue(LaunchConfiguration("num_iterations_MAP"), value_type=int)
    gmrf_params = {
        **GMRF_PARAMS,
        "map_yaml_file": map_yaml_file,
        "cell_size": cell_size,
        "GMRF_lambdaPrior_advection": lambda_advection,
        "GMRF_lambdaPrior_mass_conservation": lambda_mass_conservation,
        "GMRF_lambdaPrior_diffusion": lambda_diffusion,
        "GMRF_lambdaPrior_obstacles": lambda_obstacles,
        "num_iterations_MAP": num_iterations_map,
    }

    gmrf_wind = Node(
        package="gmrf_wind_mapping",
        executable="gmrf_wind_mapping_node",
        output="log",
        parameters=[gmrf_params],
    )

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "map_yaml_file",
                default_value=GMRF_PARAMS["map_yaml_file"],
                description="Path to the occupancy map YAML used to initialize the GMRF map.",
            ),
            DeclareLaunchArgument(
                "cell_size",
                default_value=str(GMRF_PARAMS["cell_size"]),
                description="GMRF grid cell size in meters.",
            ),
            DeclareLaunchArgument(
                "GMRF_lambdaPrior_advection",
                default_value=str(GMRF_PARAMS["GMRF_lambdaPrior_advection"]),
                description="GMRF advection prior weight.",
            ),
            DeclareLaunchArgument(
                "GMRF_lambdaPrior_mass_conservation",
                default_value=str(GMRF_PARAMS["GMRF_lambdaPrior_mass_conservation"]),
                description="GMRF mass-conservation prior weight.",
            ),
            DeclareLaunchArgument(
                "GMRF_lambdaPrior_diffusion",
                default_value=str(GMRF_PARAMS["GMRF_lambdaPrior_diffusion"]),
                description="GMRF diffusion prior weight.",
            ),
            DeclareLaunchArgument(
                "GMRF_lambdaPrior_obstacles",
                default_value=str(GMRF_PARAMS["GMRF_lambdaPrior_obstacles"]),
                description="GMRF obstacle prior weight.",
            ),
            DeclareLaunchArgument(
                "num_iterations_MAP",
                default_value=str(GMRF_PARAMS["num_iterations_MAP"]),
                description="Maximum number of GMRF MAP/Picard iterations.",
            ),
            SetEnvironmentVariable("RCUTILS_LOGGING_BUFFERED_STREAM", "1"),
            SetEnvironmentVariable("RCUTILS_COLORIZED_OUTPUT", "1"),
            gmrf_wind,
        ]
    )
