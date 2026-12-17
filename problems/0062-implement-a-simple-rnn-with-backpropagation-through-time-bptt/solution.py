import torch
import torch.nn as nn

class SimpleRNN(nn.Module):
    def __init__(self, input_size: int, hidden_size: int, output_size: int):
        super(SimpleRNN, self).__init__()

        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size

        self.rnn_cell = nn.RNNCell(
            input_size, hidden_size, nonlinearity='tanh'
        )
        self.fc = nn.Linear(hidden_size, output_size)

        with torch.no_grad():
            self.rnn_cell.weight_ih.normal_(0.0, 0.01)
            self.rnn_cell.weight_hh.normal_(0.0, 0.01)
            self.fc.weight.normal_(0.0, 0.01)

            self.rnn_cell.bias_ih.zero_()
            self.rnn_cell.bias_hh.zero_()
            self.fc.bias.zero_()

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        T = x.shape[0]

        h_t = torch.zeros(
            1,
            self.hidden_size,
            dtype=x.dtype,
            device=x.device
        )

        outputs = []

        for t in range(T):
            x_t = x[t].unsqueeze(0)
            h_t = self.rnn_cell(x_t, h_t)
            y_t = self.fc(h_t)
            outputs.append(y_t)

        return torch.cat(outputs, dim=0)

    def backward(self, x: torch.Tensor, y: torch.Tensor,
                 learning_rate: float) -> None:

        self.zero_grad()

        y_pred = self.forward(x)

        y_target = y.reshape_as(y_pred)

        loss = 0.5 * torch.sum((y_pred - y_target) ** 2)

        loss.backward()

        with torch.no_grad():
            for param in self.parameters():
                if param.grad is not None:
                    param -= learning_rate * param.grad
