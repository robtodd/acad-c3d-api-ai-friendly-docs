This interface declares common methods for Terrain Surfaces.

\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public interface ITerrainSurface
```

#### VB

```
Public Interface ITerrainSurface
```

#### C++

```
public interface class ITerrainSurface
```

The ITerrainSurface type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [DEMFilesDefinition](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4e803b06-23c7-4c8c-bd30-c8c376104245.htm) | Gets the definition of DEMFile associated with the surface. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ExtractBorder](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bf2c1e90-3447-8a05-d5af-4fc164640eac.htm) | Extracts the surface border information from the terrain surface. |
|  | [ExtractContours(Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b9b528d6-a165-ed80-1221-60909324e994.htm) | Extracts the surface contour information from the terrain surface at a specified elevation interval. |
|  | [ExtractContours(Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bb0da760-588c-370e-5cb6-8ff1383e6e12.htm) | Extracts the surface contour information from the terrain surface at a specified elevation interval with smoothing. |
|  | [ExtractContours(Double, Double, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/80c42617-6f06-3718-6663-0ae9e7c1521a.htm) | Extracts the surface contour information from the terrain surface at a specified elevation range and interval. |
|  | [ExtractContours(Double, Double, Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3469a080-cfe4-c55e-4f71-cbe0c61fda55.htm) | Extracts the surface contour information from the terrain surface at a specified elevation range and interval with smoothing. |
|  | [ExtractContoursAt(Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9669f158-5ade-2c87-f2b0-63b7a9286496.htm) | Extracts the surface contour information from the terrain surface at a specified elevation. |
|  | [ExtractContoursAt(Double, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a2bded9c-8c6a-4523-06e5-f4f632f1f095.htm) | Extracts the surface contour information from the terrain surface at a specified elevation with smoothing. |
|  | [ExtractGridded](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/11c838b3-dd47-af3c-666b-86de12bd5d5a.htm) | Extracts the surface grid information from the terrain surface. |
|  | [ExtractMajorContours(SurfaceExtractionSettingsType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c185fdac-ee9d-7c49-98c2-14c98d5e5e3e.htm) | Extracts the surface major contour information from the terrain surface. |
|  | [ExtractMajorContours(SurfaceExtractionSettingsType, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b1730157-8da0-7b6d-a1da-a1782db3cdc8.htm) | Extracts the surface major contour information from the terrain surface. |
|  | [ExtractMinorContours(SurfaceExtractionSettingsType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e5253853-eebf-8833-2c99-43f9cc115ad9.htm) | Extracts the surface minor contour information from the terrain surface. |
|  | [ExtractMinorContours(SurfaceExtractionSettingsType, ContourSmoothingType, Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7dfed106-d401-fd74-29ca-37eddf027471.htm) | Extracts the surface minor contour information from the terrain surface. |
|  | [ExtractWatershed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6a9db624-6284-2987-5754-ed302fdbf4d2.htm) | Extracts the surface watershed information from the terrain surface. |
|  | [GetTerrainProperties](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6d854e4c-76bf-5cac-85ad-d3beabcf6ae9.htm) | Gets the Terrain properties of the surface. |
|  | [RaiseSurface](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cff1dc56-83af-4147-a6a7-f91962be7850.htm) | Raises or lowers the surface. |
|  | [SampleElevations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0d442419-d6e1-0351-007d-e480fcec4d04.htm) | Gets the sampled points along a curve entity. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
