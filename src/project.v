`default_nettype none

module tt_um_example (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,   // uo_out[7:0] = LED7..LED0 progresivos segun ocupados
    input  wire [7:0] uio_in,   // uio_in[0]=BTN0(entrada), uio_in[1]=BTN1(salida), uio_in[2]=BTN2(reinicio)
    output wire [7:0] uio_out,  // uio_out[3:0]=ocupados (0..8), uio_out[7:4]=disponibles (8..0)
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    wire btn0 = uio_in[0];
    wire btn1 = uio_in[1];
    wire btn2 = uio_in[2];

    reg [2:0] b0_prev, b1_prev, b2_prev;
    reg [3:0] ocupados;

    wire b0_rise = btn0 & ~b0_prev[0];
    wire b1_rise = btn1 & ~b1_prev[0];
    wire b2_rise = btn2 & ~b2_prev[0];

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            b0_prev  <= 3'b000;
            b1_prev  <= 3'b000;
            b2_prev  <= 3'b000;
            ocupados <= 4'd0;
        end else if (ena) begin
            b0_prev <= {b0_prev[1:0], btn0};
            b1_prev <= {b1_prev[1:0], btn1};
            b2_prev <= {b2_prev[1:0], btn2};

            if (b2_rise) begin
                ocupados <= 4'd0;
            end else if (b0_rise && !b1_rise) begin
                if (ocupados < 4'd8)
                    ocupados <= ocupados + 4'd1;
            end else if (b1_rise && !b0_rise) begin
                if (ocupados > 4'd0)
                    ocupados <= ocupados - 4'd1;
            end
        end
    end

    wire [3:0] disponibles = 4'd8 - ocupados;

    assign uo_out[0] = (ocupados >= 4'd1);
    assign uo_out[1] = (ocupados >= 4'd2);
    assign uo_out[2] = (ocupados >= 4'd3);
    assign uo_out[3] = (ocupados >= 4'd4);
    assign uo_out[4] = (ocupados >= 4'd5);
    assign uo_out[5] = (ocupados >= 4'd6);
    assign uo_out[6] = (ocupados >= 4'd7);
    assign uo_out[7] = (ocupados >= 4'd8);

    assign uio_out = {disponibles, ocupados};
    assign uio_oe  = 8'b11111111;

    wire _unused = &{ui_in, b0_prev[2:1], b1_prev[2:1], b2_prev[2:1], uio_in[7:3], 1'b0};

endmodule

