import hydra
from omegaconf import DictConfig


@hydra.main(config_path="../configs", config_name="base", version_base=None)
def main(config: DictConfig) -> None:
    print(config)


if __name__ == "__main__":
    main()
