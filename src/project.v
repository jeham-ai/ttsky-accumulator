// Copyright (c) 2026 Jeham
// SPDX-License-Identifier: Apache-2.0
`default_nettype none
module tt_um_jeham_accumulator (
 input wire [7:0] ui_in,
 output wire [7:0] uo_out,
 input wire [7:0] uio_in,
 output wire [7:0] uio_out,
 output wire [7:0] uio_oe,
 input wire ena, clk, rst_n
);
 wire valid;
 accumulator core(.clk(clk), .rst_n(rst_n), .enable(ena & uio_in[0]),
                  .data_in(ui_in), .sum_out(uo_out), .valid(valid));
 assign uio_out = {6'b0,valid,1'b0};
 assign uio_oe = 8'b00000010;
 wire _unused = &{uio_in[7:1],1'b0};
endmodule
`default_nettype wire
