Contains a wide array of information about a corridor and methods for determining locations relative
to the corridor. Used in the creation of custom subassemblies.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbRuntimeState>]\
    [Autodesk.Civil.RuntimeRuntimeState](RuntimeState.md)\
      Autodesk.Civil.RuntimeCorridorState\
\
\
**Namespace:** [Autodesk.Civil.Runtime](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CorridorState : RuntimeState
```

#### VB

```
Public NotInheritable Class CorridorState
	Inherits RuntimeState
```

#### C++

```
public ref class CorridorState sealed : public RuntimeState
```

The CorridorState type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CurrentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/75a3d32a-9b0a-5dff-03a2-dbddfafb50bc.htm) | Gets the current alignment where Subassembly is being applied. |
|  | [CurrentAlignmentIsOffsetAlignment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b77c0688-ccbd-779a-9cdf-764606a00744.htm) | Returns true if current processing state is along an offset alignment. |
|  | [CurrentAssemblyElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f1dc9281-92fe-83f2-65b4-e453b9c15a83.htm) | Returns elevation difference from profile grade line elevation where current assembly is being applied. |
|  | [CurrentAssemblyFixedElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ae30cb4e-92b8-122b-5d22-891a2ddfeae5.htm) | If the CurrentAssemblyOffsetIsFixed property returns True, this property is the fixed elevation difference of the offset assembly portion from the baseline assembly portion. |
|  | [CurrentAssemblyFixedOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7e985d4b-3b53-6c94-6ba2-6dd4f2fa2328.htm) | If the CurrentAssemblyOffsetIsFixed property returns True, this property is the fixed offset distance of the offset assembly portion from the baseline assembly portion. |
|  | [CurrentAssemblyId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3cde9821-49e8-1847-84eb-f676761db9f8.htm) | Gets the ObjectId of the current Assembly being applied. |
|  | [CurrentAssemblyName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dd089427-22e6-4fbd-9e8f-45f5775da7b1.htm) | Gets the name of the current Assembly being applied. |
|  | [CurrentAssemblyOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f57c6c8e-83a1-42d7-fe26-dd03d385822e.htm) | Returns offset from baseline alignment where current assembly is being applied. |
|  | [CurrentAssemblyOffsetIsFixed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7f1d7446-fdfc-fafe-a110-d5cfc25c139d.htm) | Returns true if current processing state is along offset portion of assembly without offset alignment defined. |
|  | [CurrentBaselineId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/26ce56f6-3494-3513-ffc9-2baacdd8acd0.htm) | Gets the current baseline alignment where a Subassembly is being applied. |
|  | [CurrentCorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3cfff829-b08c-d987-f9c4-8d7daa28e5fe.htm) | Gets the OjbectId of the current Corridor being applied. |
|  | [CurrentCorridorName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1e6f96b3-b564-7d3b-d877-ff733976e440.htm) | Gets the name of the current Corridor being applied. |
|  | [CurrentElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/15b3120f-53b5-8f9e-c3ce-8974fd23d96c.htm) | Gets the current elevation. |
|  | [CurrentMacroName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4d0f02ba-3b82-4695-fc04-62f81cd73fb9.htm) | Gets the current macro name.  (Inherited from [RuntimeState](RuntimeState.md)) |
|  | [CurrentMacroProject](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/722035e2-1f7b-10f3-96c0-c586ee1f4945.htm) | Gets the current macro project.  (Inherited from [RuntimeState](RuntimeState.md)) |
|  | [CurrentOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f952090c-4600-0a49-4f8f-5ecf69ed7174.htm) | Gets the current offset. |
|  | [CurrentProfileId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dc1b15c2-33a0-5495-654f-04042cb66b7c.htm) | Gets the current profile where Subassembly is being applied. |
|  | [CurrentRegionEndStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3daf99d4-92af-a3ad-f958-0c06aaffbf6f.htm) | Gets the current region's end station where a Subassembly is being applied. |
|  | [CurrentRegionStartStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3b080097-cb79-f063-bccd-db8fb7ac3fd4.htm) | Gets the current region's start station where a Subassembly is being applied. |
|  | [CurrentStation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ce4895f1-f0b7-5c52-546e-cd02b81721bf.htm) | Gets the current baseline alignment station where a Subassembly is being applied. |
|  | [CurrentSubassemblyElevation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2cd100b6-6ca7-547d-b265-ac42d2fa5d75.htm) | Returns the elevation difference from the assembly origin where the current subassembly is being applied. |
|  | [CurrentSubassemblyId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/574b94b5-ddb3-8801-ef19-69364a6419f8.htm) | Gets the ObjectId of the current Subassembly being applied. |
|  | [CurrentSubassemblyName](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/58089c76-92f2-e7b5-7080-9455b8623002.htm) | Gets the name of the current Subassembly being applied. |
|  | [CurrentSubassemblyOffset](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3a01c5c8-f2ab-487c-1030-75ea3450f1ed.htm) | Returns the offset from assembly origin where the current subassembly is being applied. |
|  | [CurrentSubassemblyVersion](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5d5ef4d7-3dce-6148-c9ab-f317a8dceb80.htm) | Sets the version of the current Subassembly being applied. |
|  | [LayoutModeDisplayType](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df23e48e-ffbf-88a2-e8eb-1b9a19ce688e.htm) | Gets or sets the corridor state's display mode. |
|  | [Links](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fa3a2e3d-1781-4b8e-ef74-5f85669d2900.htm) | Gets the collection of links. |
|  | [Mode](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/743b759f-00d5-6bef-e51e-a0a7b29cae87.htm) | Gets corridor state's mode. |
|  | [ParamsAlignment](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2c2fad67-c884-1b3d-dffe-e4c79dd9c329.htm) | Gets the collection of alignment parameters. |
|  | [ParamsAlignmentGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f801dc4d-177d-d6a3-aa5e-630cc5c4bd22.htm) | ParamsAlignmentGlobal |
|  | [ParamsBool](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5202b3f7-4f67-d431-d922-5c49af78cae8.htm) | Gets the collection of boolean parameters. |
|  | [ParamsBoolGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fd0bd481-2697-0019-b467-0cf87a1f3905.htm) | ParamsBoolGlobal |
|  | [ParamsDouble](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fe2449ee-77c6-74c9-9eea-3d595838150a.htm) | Gets the collection of double parameters. |
|  | [ParamsDoubleGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7d860e5b-a1c2-d050-beb5-411524fed29a.htm) | ParamsDoubleGlobal |
|  | [ParamsElevationTarget](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dfec2a56-4c5f-2d4d-0a23-544d4aef7426.htm) | Gets the collection of elevation parameters. |
|  | [ParamsElevationTargetGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/233faca8-7d77-a24e-a7d5-d5b907d7d214.htm) | ParamsElevationGlobal |
|  | [ParamsLong](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3bcc2f9-463b-aacd-e840-9e5372af901d.htm) | Gets the collection of long parameters. |
|  | [ParamsLongGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0239502d-deae-07d9-ab59-ff6c7e376547.htm) | ParamsLongGlobal |
|  | [ParamsOffsetTarget](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2b346465-a04c-f3ad-57a2-28ffc791430c.htm) | Gets the collection of offset target parameters. |
|  | [ParamsOffsetTargetGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4d7f4ce3-e119-5bec-7c2e-13c13a7fadc9.htm) | ParamsOffsetTargetGlobal |
|  | [ParamsPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b92b397f-8a6a-9ba9-e87a-fd1e70b2aa44.htm) | Gets the collection of marked point parameters. |
|  | [ParamsPointGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bc3268e4-1ad7-e24e-3371-839964af6f41.htm) | ParamsPointGlobal |
|  | [ParamsProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/266fc8aa-31ef-0e68-e198-45425c7a3749.htm) | Gets the collection of profile parameters. |
|  | [ParamsProfileGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/061efd51-10db-bd8a-903a-7e42c0717286.htm) | ParamsProfileGlobal |
|  | [ParamsString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0315618e-df7c-4c03-369c-beeba78db20a.htm) | Gets the collection of string parameters. |
|  | [ParamsStringGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5bdd580f-30be-8836-a695-db322b0f0689.htm) | ParamsStringGlobal |
|  | [ParamsSurface](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7358d0f4-177b-5652-36a7-96c54bf0d402.htm) | Gets the collection of surface parameters. |
|  | [ParamsSurfaceGlobal](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7f1766a0-45e5-f54c-22b3-9eba6024a693.htm) | ParamsSurfaceGlobal |
|  | [Points](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/17b6b601-e43d-de2c-e722-35fe9722face.htm) | Gets the collection of points. |
|  | [ResourceStringString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/94fa5674-440f-d36a-481d-a0e267d40aed.htm) |  |
|  | [ResourceStringUInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c7d53c83-3f2a-c3db-70aa-19cb88c2f5a0.htm) | Converts a resource id (numeric) to a resource string from the current subassembly's resource module. |
|  | [Shapes](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f279f54c-afcd-512b-72c1-496ce90d4eaf.htm) | Gets the collection of shapes. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [IntersectAlignment(ObjectId, ObjectId, IPoint, Boolean)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8903e40c-df17-a8e3-e4a4-04fcc0ab6074.htm) | Intersects a ray with an alignment, with no maximum distance specified. |
|  | [IntersectAlignment(ObjectId, ObjectId, IPoint, Boolean, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/53f180ab-244c-d466-6770-ee3c7b68eca7.htm) | Intersects a ray with an alignment. |
|  | [IntersectLink](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c16468d3-0451-010f-e5e6-6ed8780d8a14.htm) | Intersects a ray with an assembly's links. |
|  | [IntersectSurface(ObjectId, ObjectId, IPoint, Boolean, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b977669c-1fe4-6701-bbf3-7ae4cff2df2b.htm) | Intersects a ray with a surface, with no maximum ray distance. |
|  | [IntersectSurface(ObjectId, ObjectId, IPoint, Boolean, Double, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c4646a9b-34ed-ed89-67ce-e7644c03f8d5.htm) | Intersects a ray with a surface. |
|  | [IntersectSurface(ObjectId, ObjectId, IPoint, Boolean, Double, Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a2b83d6b-92f8-1fa0-5f92-03c8569c2eb3.htm) | Intersects a ray with a surface, with no maximum ray distance and a maximum number of wanted intersection points. |
|  | [IsAboveSurface(ObjectId, ObjectId, IPoint)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4c87f503-90eb-3edc-514a-15b1f4d4e7e3.htm) | Determines if roadway point is above a surface, with no minimum distance specified. |
|  | [IsAboveSurface(ObjectId, ObjectId, IPoint, Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/10405e74-b1ac-1c0a-ddf2-b5e89e27d804.htm) | Determines if roadway point is above a surface. |
|  | [RecordError](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/44f5ef4d-3653-1845-cd17-a04744bc5647.htm) | Record error. |
|  | [SampleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6535bf4e-5b1d-3d69-8ae6-5c4c770fa9b3.htm) | Samples elevation along an existing surface. |
|  | [SetAxisOfRotationCrownPoint](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7e11ca1f-c29f-195a-09e9-a0bdaf9b1068.htm) | If the crown point is set, the axis of rotation uses it in its calculation for a divided crown/centers pivot type/multiple group assembly case. If a crown point is not set, the default Baseline pivot behavior is be used |
|  | [SetAxisOfRotationInformation](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8f17879e-e010-5101-1410-c06e74b8c63b.htm) | Save the AOR (Axis of Rotation) information for a subassembly |
|  | [SetAxisOfRotationSERange](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/182fb5c5-89d1-3a4e-a80d-a9c6f623974e.htm) | By default, the axis of rotation calculation assumes the superelevation cross-slope set in SetAxisOfRotationInfomation applies to the full width of the subassembly. If the subassembly wants to override that behavior it can specify a starting and ending offset that indicates where superelavtion was applied. |
|  | [SoeToXyz](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eeeb03ea-46a4-7440-9537-52fea39dfcee.htm) | Transforms from assembly local station, offset, elevation (SOE) coordinates to world x,y,z coordinates. |
|  | [XyzToSoe](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a88de852-135f-5ec6-81ad-9189c7c3a96d.htm) | Transforms from world x,y,z coordinates to assembly local station, offset, elevation (SOE) coordinates. |

## See Also

#### Reference

[Autodesk.Civil.Runtime Namespace](_index.md)
