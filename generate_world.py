from data.graph import city_coords

def generate_gazebo_world(coords):
    # Standard SDF 1.8 Header with Light and Ground included directly
    header = """<?xml version="1.0" ?>
<sdf version="1.8">
  <world name="ethiopia_relaxed">
    <physics name="1ms" type="ignored">
      <max_step_size>0.001</max_step_size>
      <real_time_factor>1.0</real_time_factor>
    </physics>

    <light type="directional" name="sun">
      <cast_shadows>true</cast_shadows>
      <pose>0 0 10 0 0 0</pose>
      <diffuse>0.8 0.8 0.8 1</diffuse>
      <specular>0.2 0.2 0.2 1</specular>
      <direction>-0.5 0.1 -0.9</direction>
    </light>

    <model name="ground_plane">
      <static>true</static>
      <link name="link">
        <collision name="collision">
          <geometry><plane><normal>0 0 1</normal><size>100 100</size></plane></geometry>
        </collision>
        <visual name="visual">
          <geometry><plane><normal>0 0 1</normal><size>100 100</size></plane></geometry>
          <material>
            <ambient>0.8 0.8 0.8 1</ambient>
            <diffuse>0.8 0.8 0.8 1</diffuse>
          </material>
        </visual>
      </link>
    </model>"""

    footer = """
  </world>
</sdf>"""

    # Template using Ambient/Diffuse instead of Script for Jazzy compatibility
    model_template = """
    <model name="{name}">
      <static>true</static>
      <pose>{x} {y} 0.5 0 0 0</pose>
      <link name="link">
        <visual name="visual">
          <geometry><cylinder><radius>0.2</radius><length>1.0</length></cylinder></geometry>
          <material>
            <ambient>{color_val}</ambient>
            <diffuse>{color_val}</diffuse>
          </material>
        </visual>
      </link>
    </model>"""

    print(header)
    for city, (x, y) in coords.items():
        # Addis = Blue (0 0 1 1), Others = Red (1 0 0 1)
        color_val = "0 0 1 1" if city == "Addis Ababa" else "1 0 0 1"
        clean_name = city.lower().replace(" ", "_").replace("'", "") # Clean punctuation
        print(model_template.format(name=clean_name, x=x, y=y, color_val=color_val))
    
    print(footer)

if __name__ == "__main__":
    generate_gazebo_world(city_coords)