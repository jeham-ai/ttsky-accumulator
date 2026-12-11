// Copyright (c) 2026 Jeham
// SPDX-License-Identifier: Apache-2.0
module accumulator(input wire clk, rst_n, enable, input wire [7:0] data_in, output reg [7:0] sum_out, output reg valid);
always @(posedge clk) begin
 if (!rst_n) begin sum_out <= 8'd0; valid <= 1'b0; end
 else begin
 valid <= enable;
 if (enable) sum_out <= sum_out + data_in;
 end
end
endmodule
