Encapsulates the parameters that are necessary to export solids from a corridor.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesExportCorridorSolidsParams\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class ExportCorridorSolidsParams
```

#### VB

```
Public Class ExportCorridorSolidsParams
```

#### C++

```
public ref class ExportCorridorSolidsParams
```

The ExportCorridorSolidsParams type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [ExportCorridorSolidsParams](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eae5e1c2-7e36-5df9-4e73-5ec5f5be279d.htm) | Default constructor. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CreateSolidForShape](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ad289a07-181c-a1d9-7160-6b81ff256e74.htm) | Gets or sets the flag to export solid or body for shapes |
|  | [ExcludedCodes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/49ac0316-cad7-7008-7c5f-43f883955d90.htm) | Gets or sets the excluded codes for shapes or links If one of ExcludedCodes exists, the shape or link is excluded. If one of ExcludedCodes contains multiple codes like "Top, Pave", it means only if these 2 codes both exist then the shape or link will be excluded.Example  ```  1// Export solids from the first region of the first baseline of a corridor  2using (Transaction tr = startTransaction())  3{  4    var exportParams = new ExportCorridorSolidsParams();  5    {  6        // If both "Top" and "Datum" exist, it is included.  7        exportParams.IncludedCodes = new string[] { "Top, Datum"};  8        // If both "Daylight" and "Datum" exist, it is excluded. Or if "Ditch" exists, it is excluded.  9        exportParams.ExcludedCodes = new string[] { "Daylight, Datum", "Ditch" }; 10        exportParams.ExportShapes = true; 11        exportParams.ExportLinks = true; 12        exportParams.SweepSolidForShape = false; 13        exportParams.CreateSolidForShape = true; 14    }; 15 16    Corridor corridor = corridorId.GetObject(OpenMode.ForRead) as Corridor; 17    ObjectIdCollection solids = corridor.Baselines[0].BaselineRegions[0].ExportSolids(exportParams, _database); 18    write($"\nExported {solids.Count} solids or bodies."); 19 20    tr.Commit(); 21} ``` |
|  | [ExportLinks](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/8b55cfb5-898a-0210-b351-c7c8c0573021.htm) | Gets or sets the flag to export links |
|  | [ExportShapes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/718372b0-5cff-45d0-2dd9-0a05869f2d1a.htm) | Gets or sets the flag to export shapes |
|  | [IncludedCodes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5402d3d6-e617-1581-50ef-b6e164aa30be.htm) | Gets or sets the included codes for shapes or links If one of IncludedCodes exists, the shape or link is included. If one of IncludedCodes contains multiple codes like "Top, Pave", it means if these 2 codes both exist then the shape or link will be included.Example  ```  1// Export solids from the first baseline of a corridor  2using (Transaction tr = startTransaction())  3{  4    var exportParams = new ExportCorridorSolidsParams();  5    {  6        // If both "Top" and "Datum" exist, it is included. Or if "Pave1" exists, it is included.  7        exportParams.IncludedCodes = new string[] { "Top, Datum", "Pave1" };  8        // If "Daylight" or "Ditch" exists, it is excluded.  9        exportParams.ExcludedCodes = new string[] { "Daylight", "Ditch"}; 10        exportParams.ExportShapes = true; 11        exportParams.ExportLinks = true; 12        exportParams.SweepSolidForShape = false; 13        exportParams.CreateSolidForShape = true; 14    }; 15 16    Corridor corridor = corridorId.GetObject(OpenMode.ForRead) as Corridor; 17    ObjectIdCollection solids = corridor.Baselines[0].ExportSolids(exportParams, _database); 18    write($"\nExported {solids.Count} solids or bodies."); 19 20    tr.Commit(); 21} ``` |
|  | [SweepSolidForShape](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a25c747c-1548-75c9-921a-0f24ae78c5ce.htm) | If shapes are exported as solid, gets or sets the flag to use sweep method or not |

## Remarks

One shape or link will be exported or not depends on:
1.) all codes in IncludedCodes could be found in its codes collection.
2.) all codes in ExcludedCodes couldn't be found in its codes collection.
3.) if one code is found in both IncludedCodes and ExcludedCodes, the shape or link includes that code won't be exported.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
