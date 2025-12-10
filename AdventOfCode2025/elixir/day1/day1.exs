defmodule Day1 do
  # does erlang mod works similar to python?
  def rotate(direction, start, distance) do
    if direction == "L" do
      # IO.puts "Operate: #{direction} | #{start} | #{distance} => #{Integer.mod(start - distance, 100)}"
      Integer.mod(start - distance, 100)
    else
      Integer.mod(start + distance, 100)
    end
  end

  def read_file_line_by_line(file_path) do
    # 1. Use File.stream! to open the file and create a stream of lines
    # :read mode is implicit, and it raises an error on failure.
    initial_state = {50, 0, 1}
    File.stream!(file_path)
    |> Enum.reduce(initial_state, fn line, {current_start, password, line_number} ->
      # 'current_start' holds the value returned from the PREVIOUS iteration

      command = String.trim(line)
      direction = String.at(command, 0)
      distance = String.to_integer(String.slice(command, 1, String.length(command) - 1))

      # 1. Calculate the new state
      new_start = rotate(direction, current_start, distance)
      new_password =
        if new_start == 0 do
          password + 1
        else
          password
        end
      IO.puts "Line #{line_number} : #{command} => #{direction} | #{distance} => #{new_start} | #{password}"

      # 2. Return the new state so it becomes the 'current_start' for the next line
      {new_start, new_password, line_number + 1}
    end)
  end



  # Define an entry point function, often called 'main',
  # to hold the script's execution logic
  def part1(file_name) do
    IO.puts "Starting script..."
    result = read_file_line_by_line(file_name)
    IO.puts "Result: #{result}"
  end
end

# Call the entry point function to run the script
Day1.part1("day1_sample.txt")
# Day1.part1("day1.txt")
