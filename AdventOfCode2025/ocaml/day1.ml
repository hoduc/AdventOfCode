let part1 filename processor =
  let rec read_loop ic line_number =
    (* 1. Attempt to read a single line *)
    match In_channel.input_line ic with
    | Some line ->
        (* Success: Process the line, then continue the loop *)
        processor line_number line;
        read_loop ic (line_number + 1)
    | None ->
        (* Failure: End of file reached, stop the recursion *)
        ()
  in

  try
    (* 2. Use with_open_text for safe resource handling *)
    In_channel.with_open_text filename (fun ic ->
      read_loop ic 1 (* Start the loop with line number 1 *)
    )
  with
  | Sys_error msg ->
      Printf.eprintf "Error processing file '%s': %s\n" filename msg
  | e ->
      Printf.eprintf "An unexpected error occurred: %s\n" (Printexc.to_string e)

(* --- Example Usage --- *)

let my_line_processor num line_content =
  Printf.printf "Line %d (Length %d): %s\n" num (String.length line_content) line_content

let () =  
  part1 "day1_sample.txt" my_line_processor;
  Printf.printf "File reading finished.\n"