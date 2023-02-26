> **clover2D** is a **[noise brush](Noise-Brushes)** that generates two-dimensional noise using [Clover Noise](https://github.com/ItsVerday/clover-noise).

<!-- TOC -->
- [Parameters](#parameters)
- [Download](#download)
<!-- END -->

## Parameters

Parameter | Description
--------- | -----------
**Mode**   | See below
**Direction**  | Ground axis
**Scale**      | Scale of the noise texture
**Contrast**   | Adjusts the contrast of the height-map. The default value of `50` represents the mid-point, valueas towards `100` increase the depth of high and low values. Where as values towards `0` produces smoother terrain. For low number of *Iterations* or *Octaves*, it might be necessary to increase the contrast.
**Shift**      | Shift the mid-point of the height-map. The default value of `50` represents the normal mid-point.
**Noise**      | Additional color noise (without affecting the noise texture)
**Tile X** | Tile offset on the X-axis
**Tile Y** | Tile offset on the Y-axis

**Tile X** and **Tile Y** parameters are used to generate noise over multiple adjacent volumes. For instance, to create a texture that exceeds the 256<sup>2</sup> size limit.

<!-- DW clover2D -->
## Download
View the shaders below or [download the latest release](https://github.com/lachlanmcdonald/magicavoxel-shaders/releases):
- [noise/clover2D](https://raw.githubusercontent.com/lachlanmcdonald/magicavoxel-shaders/master/shader/noise/clover2D.txt)
<!-- END -->
