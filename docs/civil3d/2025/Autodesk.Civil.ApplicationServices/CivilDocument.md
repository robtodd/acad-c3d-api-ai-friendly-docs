The CivilDocument class. This is the root object for accessing settings, styles, and C3D entities, Alignment etc.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.ApplicationServicesCivilDocument\
\
\
**Namespace:** [Autodesk.Civil.ApplicationServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CivilDocument : DisposableWrapper
```

#### VB

```
Public NotInheritable Class CivilDocument
	Inherits DisposableWrapper
```

#### C++

```
public ref class CivilDocument sealed : public DisposableWrapper
```

The CivilDocument type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AssemblyCollection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d9c9bae6-168e-79b9-44d9-b7c7d19091c0.htm) | Gets the ObjectId collection of Assembly objects in the drawing. |
|  | [CogoPoints](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/eb86a0a6-7cba-a55a-9d27-d7ec55a7102f.htm) | Gets the collection of all CogoPoints in the drawing. |
|  | [CorridorCollection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/90977662-c086-d5fd-e7b7-ea5b4fd79f39.htm) | Gets the ObjectId collection of Corridor objects in the drawing. |
|  | [CorridorState](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/da693f79-dab4-24ab-fecc-d80294d9b4e9.htm) | Gets the CorridorState object, which is used for the creation of custom subassemblies. |
|  | [IsCorridorSectionViewActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e123775d-2b6a-97d8-06a4-0af7dc0d1d87.htm) | Returns true if the corridor section view is active in the current document. |
|  | [IsDriveActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3804ab28-7fa0-b4e7-4bce-d23e9efee28c.htm) | Returns true if the corridor section view is active in the current document. |
|  | [IsSectionEditorCorridorReferenceObject](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4d07dc5d-db29-768c-471f-67a30a65f150.htm) | Returns true if the corridor edited in corridor section view is reference corridor. |
|  | [NetworkState](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3d6a916a-8b6b-d953-cf69-98957f91bdad.htm) | Gets the drawing's PipeNetworkState object. |
|  | [ParcelUDPClassifications](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/77727af0-68b3-8126-1a6d-0b883c7b9b1b.htm) | Gets the collection containing all Parcel user defined property classifications in the drawing. |
|  | [ParcelUDPs](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/244cc1c6-9c42-1c2d-4786-117db8d190b6.htm) | Gets the collection containing all Parcel user defined properties in the drawing. |
|  | [PointGroups](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0cb7c459-39ac-da10-1d67-bacb16f8f75f.htm) | Gets the collection of all PointGroups in the drawing. |
|  | [PointUDPClassifications](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c4028848-a045-d6ec-3961-d45ee00b4593.htm) | Gets the collection of all CogoPoint user defined property classifications in the drawing. |
|  | [PointUDPs](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/deea0cbf-2c6c-f7c5-dc5e-7bbdc3b78079.htm) | Gets the collection containing all CogoPoint user defined properties in the drawing. |
|  | [Settings](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e7252125-d8db-9f76-ef8f-98cf7f86dd23.htm) | Gets the root object for Civil 3D settings. |
|  | [Styles](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0d8c9704-357a-afb1-8bc3-26d521468ae3.htm) | Gets the root object for Civil 3D styles. |
|  | [SubassemblyCollection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6f7cbb87-b3d7-1d4b-68d6-b4aa2f94a3e9.htm) | Gets the ObjectId collection of SubAssembly objects in the drawing. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetAlignmentIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/768e0508-6ee6-3da7-410b-4a059f6ddcbf.htm) | Gets the objectId collection of all Alignment objects in the drawing. |
|  | [GetAlignmentTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3f1536e6-cc5e-9fbb-fb80-88a14e65c10b.htm) | Gets the objectId collection of all alignment tables. |
|  | [GetAllPointIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fe98f8e8-eccf-56f4-66fa-9e239ae815b2.htm) | Gets the objectId collection of all points in the drawing. |
|  | [GetBridgeIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8d747a04-07e8-801d-18e0-053914af3d1a.htm) | Gets the objectId collection of all bridge objects in the drawing. |
|  | [GetCatchmentGroups](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3f0555a-9450-22a7-a1e7-dd95c4a79da0.htm) | Gets the objectId collection of all catchment group objects in the drawing. |
|  | [GetCivilDocument](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f7b49ea8-ddb1-082b-4e7f-11342a95aa7b.htm) | Gets the CivilDocument object from the AutoCAD Database object. |
|  | [GetGeneralSegmentLabelIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/40b59762-60ca-9883-3df6-7c8368fed419.htm) | Gets the objectId collection of all GeneralSegmentLabel objects in the drawing. |
|  | [GetIntersectionIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/59193349-7625-03cf-0683-1569202f88cf.htm) | Gets the objectId collection of all intersection objects in the drawing. |
|  | [GetLegendTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0e6a7ce5-a44c-7073-5b0a-08ff0067cf2f.htm) | Gets the objectId collection of legend tables. |
|  | [GetNoteLabelIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bff59880-0b2d-ee3c-9488-19695b5fe2b3.htm) | Gets the objectId collection of all NoteLabel objects in the drawing. |
|  | [GetParcelSegmentTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a7aae9e5-bcf1-5c0b-d6bf-43815222b3d5.htm) | Gets the objectId collection of parcel segment tables. |
|  | [GetParcelTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5ae15cff-1cbf-dac7-ef2d-2761824c82e3.htm) | Gets the objectId collection of parcel tables. |
|  | [GetPipeNetworkIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8029ff33-58ee-b0f4-2d98-2728b388b033.htm) | Gets the pipe network object id collection. |
|  | [GetPointTableIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2832069c-7090-efb9-716a-461f6b1eb35d.htm) | Gets the objectId collection of point tables. |
|  | [GetSiteIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/866a5d5d-7684-f678-b077-36b4388bff90.htm) | Gets the objectId collection of all site objects in the drawing. |
|  | [GetSitelessAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf66a1d4-e864-b5a5-7a64-a0c8101c27ce.htm) | Gets the objectId of a siteless Alignment object by name. |
|  | [GetSitelessAlignmentIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/843bdbaa-156d-e113-05ba-e36c5c121887.htm) | Gets the objectId collection of all siteless Alignment objects in the drawing. |
|  | [GetSitelessFeatureLineIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/10980cc5-c8bd-5de2-a05a-f4d0b871120e.htm) | Gets the objectId collection of all siteless FeatureLine objects in the drawing. |
|  | [GetSurfaceIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/59b32dbe-7928-7fc4-cf12-2d16b1ce214f.htm) | Gets the objectId collection of all surface objects in the drawing. |
|  | [GetViewFrameGroupIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5348917c-5786-1471-6392-8f71e4828127.htm) | Gets the objectId collection of all view frame groups in the drawing. |

## Extension Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetPressureNetworkIdFromPipeRunPath](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/92788757-b152-577f-007c-af2d3c46b639.htm) | Gets object id of pressure network from the object id of pipe run path.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [GetPressureNetworkIdFromPipeRunProfile](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/03b3f90a-f947-eefd-806c-c123f3b9d863.htm) | Gets object id of pressure network from the object id of pipe run profile.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [GetPressurePipeNetworkIds](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2a2ae551-5034-5836-a11e-4a397869d551.htm) | Returns an ObjectIdCollection containing the ObjectId's of all the PressurePipeNetwork objects in the drawing.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [IsPressurePlanLayoutActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/50505c77-f5ff-f159-8525-e6a5003d5b49.htm) | Returns true if the pressure plan layout mode is active in the current document.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [IsPressurePlanLayoutByPathActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1d198846-97c6-0eb4-ba0c-534885f82562.htm) | Returns true if the pressure plan layout by path mode is active in the current document.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [IsPressureProfileLayoutActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cc0a8555-8ffc-bbee-df27-4be6b821a382.htm) | Returns true if the pressure profile layout mode is active in the current document.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [IsPressureProfileLayoutByPathActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1b7b2411-5558-3e41-5154-240ed4679b0f.htm) | Returns true if the pressure profile layout by path mode is active in the current document.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [SetPressurePlanLayoutActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/69b9aa59-8c7f-acbf-57af-9c9e380ff2bc.htm) | Sets pressure plan layout mode active in the current document.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [SetPressurePlanLayoutByPathActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cac75fda-8e28-5f7f-5493-c110466cbf65.htm) | Sets pressure plan layout by path mode active in the current document.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [SetPressureProfileLayoutActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/dab0c16a-acf9-8dd7-8db7-38bd4c2a3f76.htm) | Sets pressure profile layout mode active in the current document.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |
|  | [SetPressureProfileLayoutByPathActive](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/90aaa50b-0a22-6740-c45f-ed0d0a2f1311.htm) | Sets pressure profile layout by path mode active in the current document.  (Defined by [CivilDocumentPressurePipesExtension](CivilDocumentPressurePipesExtension.md)) |

## Example

####

```
1!ERROR: See log file!
```

## See Also

#### Reference

[Autodesk.Civil.ApplicationServices Namespace](_index.md)
